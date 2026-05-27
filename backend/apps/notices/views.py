from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import auth_user, guard_admin
from .models import Notice


class NoticeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notice
        fields = ['id', 'title', 'content', 'admin_id', 'top', 'status', 'create_time']


@api_view(['GET'])
def list_notices(request):
    qs = Notice.objects.all().order_by('-top', '-id')
    viewer = auth_user(request)
    if not viewer or getattr(viewer, 'role', '') != 'admin':
        qs = qs.filter(status=1)
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(title__icontains=keyword)
    status_q = request.GET.get('status')
    if status_q not in (None, ''):
        qs = qs.filter(status=int(status_q))
    page = request.GET.get('page')
    if page:
        records, total, p, s = paginate(qs, page, request.GET.get('size'))
        return Result.page(NoticeSerializer(records, many=True).data, total, p, s)
    return Result.success(NoticeSerializer(qs, many=True).data)


@api_view(['GET'])
def detail(request, pk):
    n = Notice.objects.filter(id=pk).first()
    if not n:
        return Result.error('公告不存在')
    viewer = auth_user(request)
    if (not viewer or getattr(viewer, 'role', '') != 'admin') and int(n.status) != 1:
        return Result.error('公告不存在')
    return Result.success(NoticeSerializer(n).data)


@api_view(['POST'])
def create_notice(request):
    u, err = guard_admin(request)
    if err:
        return err
    data = request.data
    n = Notice.objects.create(
        title=data.get('title') or '',
        content=data.get('content') or '',
        admin_id=u.id,
        top=int(data.get('top') or 0),
        status=int(data.get('status') or 1),
    )
    return Result.success(NoticeSerializer(n).data, '发布成功')


@api_view(['PUT'])
def update_notice(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    n = Notice.objects.filter(id=pk).first()
    if not n:
        return Result.error('公告不存在')
    data = request.data
    for f in ('title', 'content', 'top', 'status'):
        if f in data:
            setattr(n, f, data.get(f))
    n.save()
    return Result.success(NoticeSerializer(n).data, '修改成功')


@api_view(['DELETE'])
def delete_notice(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    Notice.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')
