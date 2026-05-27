from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import auth_user, guard_admin, guard_plain_user
from apps.users.models import User
from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):
    user_name = serializers.SerializerMethodField()

    class Meta:
        model = Feedback
        fields = ['id', 'user_id', 'user_name', 'type', 'title', 'content', 'reply', 'status', 'create_time']

    def get_user_name(self, obj):
        return (self.context.get('user_cache') or {}).get(obj.user_id, '')


def _ctx(records):
    ids = {r.user_id for r in records}
    return {'user_cache': {u.id: u.real_name or u.username for u in User.objects.filter(id__in=ids)}}


@api_view(['GET'])
def list_feedback(request):
    """管理员可查全部并可筛选；前台用户仅能看到本人反馈."""
    viewer = auth_user(request)
    if not viewer:
        return Result.error('请先登录')

    qs = Feedback.objects.all().order_by('-id')
    role = getattr(viewer, 'role', '')

    if role == 'admin':
        user_id = request.GET.get('user_id')
        if user_id:
            qs = qs.filter(user_id=int(user_id))
        status_q = request.GET.get('status')
        if status_q not in (None, ''):
            qs = qs.filter(status=int(status_q))
        keyword = request.GET.get('keyword')
        if keyword:
            qs = qs.filter(title__icontains=keyword)
        records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
        return Result.page(FeedbackSerializer(records, many=True, context=_ctx(records)).data, total, page, size)

    if role == 'user':
        qs = qs.filter(user_id=viewer.id)
        records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
        return Result.page(FeedbackSerializer(records, many=True, context=_ctx(records)).data, total, page, size)

    return Result.error('无权限')


@api_view(['POST'])
def create_feedback(request):
    viewer, err = guard_plain_user(request)
    if err:
        return err
    data = request.data
    if not data.get('title') or not data.get('content'):
        return Result.error('标题和内容必填')
    fb = Feedback.objects.create(
        user_id=viewer.id,
        type=data.get('type') or '建议',
        title=data.get('title'),
        content=data.get('content'),
    )
    return Result.success(FeedbackSerializer(fb, context=_ctx([fb])).data, '提交成功')


@api_view(['PUT'])
def reply_feedback(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    fb = Feedback.objects.filter(id=pk).first()
    if not fb:
        return Result.error('反馈不存在')
    fb.reply = request.data.get('reply') or ''
    fb.status = 1
    fb.save()
    return Result.success(None, '回复成功')


@api_view(['DELETE'])
def delete_feedback(request, pk):
    viewer, err = guard_plain_user(request)
    if err:
        viewer, err = guard_admin(request)
        if err:
            return err
        Feedback.objects.filter(id=pk).delete()
        return Result.success(None, '删除成功')
    fb = Feedback.objects.filter(id=pk, user_id=viewer.id).first()
    if not fb:
        return Result.error('反馈不存在或无权限')
    fb.delete()
    return Result.success(None, '删除成功')
