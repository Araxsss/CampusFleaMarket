from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import auth_user, guard_admin, guard_plain_user
from apps.orders.models import Order
from apps.users.models import User
from apps.goods.models import Goods
from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()
    user_avatar = serializers.SerializerMethodField()
    goods_title = serializers.SerializerMethodField()
    seller_id = serializers.SerializerMethodField()
    goods_cover = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'goods_id', 'goods_title', 'goods_cover', 'seller_id', 'order_id', 'user_id', 'user_name', 'user_avatar',
                  'rating', 'content', 'reply', 'status', 'create_time']

    def get_user_name(self, obj):
        c = self.context.get('user_cache') or {}
        return c.get(obj.user_id, {}).get('name', '')

    def get_user_avatar(self, obj):
        c = self.context.get('user_cache') or {}
        return c.get(obj.user_id, {}).get('avatar', '')

    def get_goods_title(self, obj):
        c = self.context.get('goods_cache') or {}
        return c.get(obj.goods_id, {}).get('title', '')

    def get_seller_id(self, obj):
        c = self.context.get('goods_cache') or {}
        return c.get(obj.goods_id, {}).get('seller_id', 0)

    def get_goods_cover(self, obj):
        c = self.context.get('goods_cache') or {}
        return c.get(obj.goods_id, {}).get('cover', '')


def _ctx(records):
    uids = {r.user_id for r in records}
    gids = {r.goods_id for r in records}
    uc = {u.id: {'name': u.real_name or u.username, 'avatar': u.avatar or ''} for u in User.objects.filter(id__in=uids)}
    gc = {g.id: {'title': g.title, 'seller_id': g.seller_id, 'cover': g.cover or ''} for g in Goods.objects.filter(id__in=gids)}
    return {'user_cache': uc, 'goods_cache': gc}


@api_view(['GET'])
def list_comments(request):
    """前台按商品浏览时仅展示正常状态；管理员可分页查看全部并按条件筛选."""
    qs = Comment.objects.all().order_by('-id')
    user = auth_user(request)
    is_admin = user and getattr(user, 'role', '') == 'admin'

    goods_id_param = request.GET.get('goods_id')
    user_id_param = request.GET.get('user_id')
    seller_id_param = request.GET.get('seller_id')

    if not is_admin:
        qs = qs.filter(status=1)
        if goods_id_param:
            qs = qs.filter(goods_id=int(goods_id_param))
        if user_id_param:
            uid_req = int(user_id_param)
            if not user or getattr(user, 'role', '') != 'user' or user.id != uid_req:
                return Result.error('无权限')
            qs = qs.filter(user_id=uid_req)
        if seller_id_param:
            sid_req = int(seller_id_param)
            if not user or getattr(user, 'role', '') != 'user' or user.id != sid_req:
                return Result.error('无权限')
            goods_ids = Goods.objects.filter(seller_id=sid_req).values_list('id', flat=True)
            qs = qs.filter(goods_id__in=goods_ids)
        records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
        return Result.page(CommentSerializer(records, many=True, context=_ctx(records)).data, total, page, size)

    if goods_id_param:
        qs = qs.filter(goods_id=int(goods_id_param))
    if user_id_param:
        qs = qs.filter(user_id=int(user_id_param))
    if seller_id_param:
        goods_ids = Goods.objects.filter(seller_id=int(seller_id_param)).values_list('id', flat=True)
        qs = qs.filter(goods_id__in=goods_ids)
    status_q = request.GET.get('status')
    if status_q not in (None, ''):
        qs = qs.filter(status=int(status_q))
    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    return Result.page(CommentSerializer(records, many=True, context=_ctx(records)).data, total, page, size)


@api_view(['POST'])
def create_comment(request):
    """仅买家可对已完成订单评价一次."""
    user, err = guard_plain_user(request)
    if err:
        return err
    uid = user.id
    data = request.data
    oid = int(data.get('order_id') or 0)
    gid = int(data.get('goods_id') or 0)
    if not oid or not gid:
        return Result.error('参数不完整')
    order = Order.objects.filter(id=oid).first()
    if not order:
        return Result.error('订单不存在')
    if order.buyer_id != uid:
        return Result.error('仅能评价本人买入的订单')
    if order.status != '已完成':
        return Result.error('订单未完成不可评价')
    if int(order.goods_id) != gid:
        return Result.error('商品与订单不匹配')
    if Comment.objects.filter(order_id=oid).exists():
        return Result.error('该订单已评价')

    c = Comment.objects.create(
        goods_id=gid,
        order_id=oid,
        user_id=uid,
        rating=int(data.get('rating') or 5),
        content=data.get('content') or '',
    )
    return Result.success(CommentSerializer(c, context=_ctx([c])).data, '评价成功')


@api_view(['PUT'])
def reply_comment(request, pk):
    """卖家可对本人商品下的评价回复一次；管理员不再具备回复权限。"""
    user, err = guard_plain_user(request)
    if err:
        return err
    c = Comment.objects.filter(id=pk).first()
    if not c:
        return Result.error('评论不存在')
    g = Goods.objects.filter(id=c.goods_id).first()
    if not g or g.seller_id != user.id:
        return Result.error('无权限回复该评价')
    if c.reply:
        return Result.error('该评价已回复')
    c.reply = request.data.get('reply') or ''
    c.save(update_fields=['reply'])
    return Result.success(None, '回复成功')


@api_view(['PUT'])
def toggle_status(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    c = Comment.objects.filter(id=pk).first()
    if not c:
        return Result.error('评论不存在')
    c.status = 0 if c.status == 1 else 1
    c.save(update_fields=['status'])
    return Result.success(None, '操作成功')


@api_view(['DELETE'])
def delete_comment(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    Comment.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')
