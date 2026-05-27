import json
from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import guard_admin, guard_login, guard_plain_user
from apps.categories.models import Category
from apps.users.models import User
from .models import Goods


class GoodsSerializer(serializers.ModelSerializer):
    category_name = serializers.SerializerMethodField()
    seller_name = serializers.SerializerMethodField()
    image_list = serializers.SerializerMethodField()

    class Meta:
        model = Goods
        fields = ['id', 'title', 'category_id', 'category_name', 'seller_id', 'seller_name',
                  'price', 'original_price', 'stock', 'cover', 'images', 'image_list',
                  'description', 'condition', 'status', 'view_count', 'favorite_count', 'create_time']

    def get_category_name(self, obj):
        cache = self.context.get('cat_cache')
        if cache is None:
            return None
        return cache.get(obj.category_id, '')

    def get_seller_name(self, obj):
        cache = self.context.get('user_cache')
        if cache is None:
            return None
        return cache.get(obj.seller_id, '')

    def get_image_list(self, obj):
        if not obj.images:
            return []
        try:
            return json.loads(obj.images)
        except Exception:
            return [s.strip() for s in obj.images.split(',') if s.strip()]


def _build_context(records):
    cat_ids = {r.category_id for r in records}
    user_ids = {r.seller_id for r in records}
    cat_cache = {c.id: c.name for c in Category.objects.filter(id__in=cat_ids)}
    user_cache = {u.id: u.real_name or u.username for u in User.objects.filter(id__in=user_ids)}
    return {'cat_cache': cat_cache, 'user_cache': user_cache}


@api_view(['GET'])
def list_goods(request):
    qs = Goods.objects.all().order_by('-id')
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(title__icontains=keyword)
    cat = request.GET.get('category_id')
    if cat:
        qs = qs.filter(category_id=int(cat))
    status_q = request.GET.get('status')
    if status_q:
        qs = qs.filter(status=status_q)
    seller = request.GET.get('seller_id')
    if seller:
        qs = qs.filter(seller_id=int(seller))
    min_price = request.GET.get('min_price')
    if min_price:
        qs = qs.filter(price__gte=float(min_price))
    max_price = request.GET.get('max_price')
    if max_price:
        qs = qs.filter(price__lte=float(max_price))

    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    ctx = _build_context(records)
    return Result.page(GoodsSerializer(records, many=True, context=ctx).data, total, page, size)


@api_view(['GET'])
def hot_goods(request):
    qs = Goods.objects.filter(status='上架').order_by('-view_count')[:8]
    records = list(qs)
    ctx = _build_context(records)
    return Result.success(GoodsSerializer(records, many=True, context=ctx).data)


@api_view(['GET'])
def latest_goods(request):
    qs = Goods.objects.filter(status='上架').order_by('-id')[:8]
    records = list(qs)
    ctx = _build_context(records)
    return Result.success(GoodsSerializer(records, many=True, context=ctx).data)


@api_view(['GET'])
def detail(request, pk):
    g = Goods.objects.filter(id=pk).first()
    if not g:
        return Result.error('商品不存在')
    g.view_count = (g.view_count or 0) + 1
    g.save(update_fields=['view_count'])
    ctx = _build_context([g])
    return Result.success(GoodsSerializer(g, context=ctx).data)


@api_view(['POST'])
def create_goods(request):
    u, err = guard_plain_user(request)
    if err:
        return err
    data = request.data
    seller_id = u.id
    if not data.get('title'):
        return Result.error('标题必填')
    imgs = data.get('images')
    if isinstance(imgs, list):
        imgs = json.dumps(imgs, ensure_ascii=False)
    g = Goods.objects.create(
        title=data.get('title'),
        category_id=int(data.get('category_id') or 0),
        seller_id=seller_id,
        price=data.get('price') or 0,
        original_price=data.get('original_price') or None,
        stock=int(data.get('stock') or 1),
        cover=data.get('cover') or '',
        images=imgs or '',
        description=data.get('description') or '',
        condition=data.get('condition') or '九成新',
        status='待审核',
    )
    ctx = _build_context([g])
    return Result.success(GoodsSerializer(g, context=ctx).data, '发布成功，待审核')


@api_view(['PUT'])
def update_goods(request, pk):
    u, err = guard_login(request)
    if err:
        return err
    g = Goods.objects.filter(id=pk).first()
    if not g:
        return Result.error('商品不存在')
    role = getattr(u, 'role', '')
    if role != 'admin' and not (role == 'user' and g.seller_id == u.id):
        return Result.error('无权限')
    data = request.data
    imgs_raw = data.get('images')
    imgs_val = json.dumps(imgs_raw, ensure_ascii=False) if isinstance(imgs_raw, list) else None
    editable = ('title', 'category_id', 'price', 'original_price', 'stock',
                'cover', 'images', 'description', 'condition', 'status')
    if role != 'admin':
        editable = ('title', 'category_id', 'price', 'original_price', 'stock',
                    'cover', 'images', 'description', 'condition')
    for f in editable:
        if f == 'images' and imgs_val is not None:
            setattr(g, 'images', imgs_val)
        elif f in data:
            setattr(g, f, data.get(f))
    g.save()
    ctx = _build_context([g])
    return Result.success(GoodsSerializer(g, context=ctx).data, '修改成功')


@api_view(['DELETE'])
def delete_goods(request, pk):
    u, err = guard_login(request)
    if err:
        return err
    g = Goods.objects.filter(id=pk).first()
    if not g:
        return Result.error('商品不存在')
    role = getattr(u, 'role', '')
    if role != 'admin' and not (role == 'user' and g.seller_id == u.id):
        return Result.error('无权限')
    Goods.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')


@api_view(['PUT'])
def audit_goods(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    g = Goods.objects.filter(id=pk).first()
    if not g:
        return Result.error('商品不存在')
    pass_ = request.data.get('pass')
    g.status = '上架' if pass_ else '下架'
    g.save(update_fields=['status'])
    return Result.success(None, '审核成功')


@api_view(['PUT'])
def change_status(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    g = Goods.objects.filter(id=pk).first()
    if not g:
        return Result.error('商品不存在')
    status = request.data.get('status')
    if status not in ('待审核', '上架', '下架', '已售'):
        return Result.error('状态非法')
    g.status = status
    g.save(update_fields=['status'])
    return Result.success(None, '状态已更新')
