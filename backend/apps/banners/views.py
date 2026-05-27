from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import auth_user, guard_admin
from .models import Banner


class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = ['id', 'title', 'image', 'link', 'position', 'sort', 'status', 'create_time']


@api_view(['GET'])
def list_banners(request):
    qs = Banner.objects.all().order_by('sort', 'id')
    viewer = auth_user(request)
    if not viewer or getattr(viewer, 'role', '') != 'admin':
        qs = qs.filter(status=1)
    position = request.GET.get('position')
    if position:
        qs = qs.filter(position=position)
    status_q = request.GET.get('status')
    if status_q not in (None, ''):
        qs = qs.filter(status=int(status_q))
    page = request.GET.get('page')
    if page:
        records, total, p, s = paginate(qs, page, request.GET.get('size'))
        return Result.page(BannerSerializer(records, many=True).data, total, p, s)
    return Result.success(BannerSerializer(qs, many=True).data)


@api_view(['POST'])
def create_banner(request):
    _, err = guard_admin(request)
    if err:
        return err
    data = request.data
    b = Banner.objects.create(
        title=data.get('title') or '',
        image=data.get('image') or '',
        link=data.get('link') or '',
        position=data.get('position') or 'home',
        sort=int(data.get('sort') or 0),
        status=int(data.get('status') or 1),
    )
    return Result.success(BannerSerializer(b).data, '新增成功')


@api_view(['PUT'])
def update_banner(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    b = Banner.objects.filter(id=pk).first()
    if not b:
        return Result.error('Banner 不存在')
    data = request.data
    for f in ('title', 'image', 'link', 'position', 'sort', 'status'):
        if f in data:
            setattr(b, f, data.get(f))
    b.save()
    return Result.success(BannerSerializer(b).data, '修改成功')


@api_view(['DELETE'])
def delete_banner(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    Banner.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')
