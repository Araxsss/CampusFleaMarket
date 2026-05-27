from rest_framework import serializers
from rest_framework.decorators import api_view

from apps.common.result import Result
from apps.common.pagination import paginate
from apps.common.authz import guard_admin
from .models import LoginLog


class LoginLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginLog
        fields = ['id', 'user_id', 'username', 'ip', 'ua', 'login_time', 'result']


@api_view(['GET'])
def list_logs(request):
    _, err = guard_admin(request)
    if err:
        return err
    qs = LoginLog.objects.all().order_by('-id')
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(username__icontains=keyword)
    result_q = request.GET.get('result')
    if result_q:
        qs = qs.filter(result=result_q)
    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    return Result.page(LoginLogSerializer(records, many=True).data, total, page, size)


@api_view(['DELETE'])
def delete_log(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    LoginLog.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')


@api_view(['DELETE'])
def clear_logs(request):
    _, err = guard_admin(request)
    if err:
        return err
    LoginLog.objects.all().delete()
    return Result.success(None, '已清空')
