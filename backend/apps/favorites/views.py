from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.authz import guard_plain_user
from apps.goods.models import Goods
from apps.goods.views import GoodsSerializer, _build_context
from .models import Favorite


@api_view(['GET'])
def list_favorites(request):
    user, err = guard_plain_user(request)
    if err:
        return err
    user_id = user.id
    favs = Favorite.objects.filter(user_id=int(user_id)).order_by('-id')
    gids = [f.goods_id for f in favs]
    goods_list = list(Goods.objects.filter(id__in=gids))
    goods_map = {g.id: g for g in goods_list}
    ordered = [goods_map[gid] for gid in gids if gid in goods_map]
    ctx = _build_context(ordered)
    data = GoodsSerializer(ordered, many=True, context=ctx).data
    for row, fav in zip(data, favs):
        row['favorite_id'] = fav.id
    return Result.success(data)


@api_view(['POST'])
def add_favorite(request):
    user, err = guard_plain_user(request)
    if err:
        return err
    user_id = user.id
    data = request.data
    goods_id = int(data.get('goods_id') or 0)
    if not user_id or not goods_id:
        return Result.error('参数不完整')
    g = Goods.objects.filter(id=goods_id).first()
    if not g:
        return Result.error('商品不存在')
    if g.seller_id == user_id:
        return Result.error('不能收藏自己发布的商品')
    if Favorite.objects.filter(user_id=user_id, goods_id=goods_id).exists():
        return Result.error('已收藏')
    Favorite.objects.create(user_id=user_id, goods_id=goods_id)
    g.favorite_count = (g.favorite_count or 0) + 1
    g.save(update_fields=['favorite_count'])
    return Result.success(None, '收藏成功')


@api_view(['DELETE'])
def remove_favorite(request, pk):
    user, err = guard_plain_user(request)
    if err:
        return err
    fav = Favorite.objects.filter(id=pk, user_id=user.id).first()
    if not fav:
        fav = Favorite.objects.filter(user_id=user.id, goods_id=pk).first()
    if not fav:
        return Result.error('收藏不存在')
    gid = fav.goods_id
    fav.delete()
    g = Goods.objects.filter(id=gid).first()
    if g and (g.favorite_count or 0) > 0:
        g.favorite_count = g.favorite_count - 1
        g.save(update_fields=['favorite_count'])
    return Result.success(None, '已取消收藏')
