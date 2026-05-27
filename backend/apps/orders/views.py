import datetime
import random

from django.db import transaction
from django.db.models import Q
from django.utils import timezone
from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import auth_user, guard_admin, guard_plain_user, guard_login
from apps.goods.models import Goods
from apps.users.models import User
from apps.comments.models import Comment
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    goods_title = serializers.SerializerMethodField()
    goods_cover = serializers.SerializerMethodField()
    buyer_name = serializers.SerializerMethodField()
    seller_name = serializers.SerializerMethodField()
    has_commented = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'order_no', 'goods_id', 'goods_title', 'goods_cover',
                  'buyer_id', 'buyer_name', 'seller_id', 'seller_name',
                  'amount', 'status', 'address', 'remark',
                  'pay_time', 'finish_time', 'create_time', 'has_commented']

    def get_goods_title(self, obj):
        c = self.context.get('goods_cache') or {}
        return c.get(obj.goods_id, {}).get('title', '')

    def get_goods_cover(self, obj):
        c = self.context.get('goods_cache') or {}
        return c.get(obj.goods_id, {}).get('cover', '')

    def get_buyer_name(self, obj):
        c = self.context.get('user_cache') or {}
        return c.get(obj.buyer_id, '')

    def get_seller_name(self, obj):
        c = self.context.get('user_cache') or {}
        return c.get(obj.seller_id, '')

    def get_has_commented(self, obj):
        commented_order_ids = self.context.get('commented_order_ids') or set()
        return obj.id in commented_order_ids


def _ctx(records):
    goods_ids = {r.goods_id for r in records}
    user_ids = {r.buyer_id for r in records} | {r.seller_id for r in records}
    order_ids = {r.id for r in records}
    gc = {g.id: {'title': g.title, 'cover': g.cover} for g in Goods.objects.filter(id__in=goods_ids)}
    uc = {u.id: u.real_name or u.username for u in User.objects.filter(id__in=user_ids)}
    commented_order_ids = set(Comment.objects.filter(order_id__in=order_ids).values_list('order_id', flat=True))
    return {'goods_cache': gc, 'user_cache': uc, 'commented_order_ids': commented_order_ids}


def _visible_order_ids_for_user(uid: int):
    """当前用户作为买家或卖家可见的订单."""
    return Order.objects.filter(Q(buyer_id=uid) | Q(seller_id=uid))


@api_view(['GET'])
def list_orders(request):
    """管理员可查全部并筛选；前台用户仅能看本人买家或卖家侧订单。"""
    u = auth_user(request)
    if not u:
        return Result.error('请先登录')
    qs = Order.objects.all().order_by('-id')
    if getattr(u, 'role', '') == 'admin':
        buyer = request.GET.get('buyer_id')
        if buyer:
            qs = qs.filter(buyer_id=int(buyer))
        seller = request.GET.get('seller_id')
        if seller:
            qs = qs.filter(seller_id=int(seller))
    elif getattr(u, 'role', '') == 'user':
        qs = _visible_order_ids_for_user(u.id)
        perspective = request.GET.get('perspective')
        if perspective == 'seller':
            qs = qs.filter(seller_id=u.id)
        elif perspective == 'buyer':
            qs = qs.filter(buyer_id=u.id)
    else:
        return Result.error('无权限')

    status_q = request.GET.get('status')
    if status_q:
        qs = qs.filter(status=status_q)
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(order_no__icontains=keyword)
    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    return Result.page(OrderSerializer(records, many=True, context=_ctx(records)).data, total, page, size)


@api_view(['POST'])
def create_order(request):
    _, err = guard_plain_user(request)
    if err:
        return err
    buyer_id = request.user.id
    data = request.data
    goods_id = int(data.get('goods_id') or 0)
    if not goods_id:
        return Result.error('参数不完整')

    with transaction.atomic():
        g = Goods.objects.select_for_update().filter(id=goods_id).first()
        if not g:
            return Result.error('商品不存在')
        if g.status != '上架':
            return Result.error('商品不可购买')
        if int(g.stock or 0) < 1:
            return Result.error('库存不足')
        if g.seller_id == buyer_id:
            return Result.error('不能购买自己发布的商品')

        g.stock = int(g.stock) - 1
        g.save(update_fields=['stock'])

        order_no = 'CM' + datetime.datetime.now().strftime('%Y%m%d%H%M%S') + str(random.randint(100, 999))
        o = Order.objects.create(
            order_no=order_no,
            goods_id=goods_id,
            buyer_id=buyer_id,
            seller_id=g.seller_id,
            amount=g.price,
            status='待付款',
            address=data.get('address') or '',
            remark=data.get('remark') or '',
        )

    return Result.success(OrderSerializer(o, context=_ctx([o])).data, '下单成功')


@api_view(['GET'])
def order_detail(request, pk):
    u, err = guard_login(request)
    if err:
        return err
    o = Order.objects.filter(id=pk).first()
    if not o:
        return Result.error('订单不存在')
    role = getattr(u, 'role', '')
    if role != 'admin' and u.id not in (o.buyer_id, o.seller_id):
        return Result.error('无权查看该订单')
    return Result.success(OrderSerializer(o, context=_ctx([o])).data)


@api_view(['PUT'])
def pay(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    with transaction.atomic():
        o = Order.objects.select_for_update().filter(id=pk).first()
        if not o:
            return Result.error('订单不存在')
        if o.buyer_id != u.id:
            return Result.error('无权操作该订单')
        if o.status != '待付款':
            return Result.error('当前状态不可付款')
        o.status = '待发货'
        o.pay_time = timezone.now()
        o.save(update_fields=['status', 'pay_time'])
    return Result.success(None, '付款成功')


@api_view(['PUT'])
def deliver(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    with transaction.atomic():
        o = Order.objects.select_for_update().filter(id=pk).first()
        if not o:
            return Result.error('订单不存在')
        if o.seller_id != u.id:
            return Result.error('无权操作该订单')
        if o.status != '待发货':
            return Result.error('当前状态不可发货')
        o.status = '待收货'
        o.save(update_fields=['status'])
    return Result.success(None, '发货成功')


@api_view(['PUT'])
def confirm(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    with transaction.atomic():
        o = Order.objects.select_for_update().filter(id=pk).first()
        if not o:
            return Result.error('订单不存在')
        if o.buyer_id != u.id:
            return Result.error('无权操作该订单')
        if o.status != '待收货':
            return Result.error('当前状态不可确认收货')
        o.status = '已完成'
        o.finish_time = timezone.now()
        o.save(update_fields=['status', 'finish_time'])
        g = Goods.objects.select_for_update().filter(id=o.goods_id).first()
        if g:
            g.status = '已售'
            g.save(update_fields=['status'])
    return Result.success(None, '已确认收货')


@api_view(['PUT'])
def cancel(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    with transaction.atomic():
        o = Order.objects.select_for_update().filter(id=pk).first()
        if not o:
            return Result.error('订单不存在')
        if o.buyer_id != u.id:
            return Result.error('无权取消该订单')
        if o.status != '待付款':
            return Result.error('仅「待付款」订单可取消')
        g = Goods.objects.select_for_update().filter(id=o.goods_id).first()
        if g:
            g.stock = int(g.stock or 0) + 1
            g.save(update_fields=['stock'])
        o.status = '已取消'
        o.save(update_fields=['status'])
    return Result.success(None, '订单已取消')


@api_view(['DELETE'])
def delete_order(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    Order.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')
