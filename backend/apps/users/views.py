import random
import string
from rest_framework.decorators import api_view
from rest_framework.exceptions import AuthenticationFailed
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.conf import settings

from apps.common.result import Result
from apps.common.auth import make_token
from apps.common.password import hash_password, check_password
from apps.common.pagination import paginate
from apps.common.authz import guard_admin
from apps.loginlogs.models import LoginLog
from .models import User, AdminUser
from .serializers import UserSerializer, AdminUserSerializer


def _record_login(username, result, ip, ua, user_id=None):
    LoginLog.objects.create(
        user_id=user_id,
        username=username,
        ip=ip[:50] if ip else '',
        ua=(ua or '')[:500],
        result=result,
    )


def _client_meta(request):
    ip = request.META.get('HTTP_X_FORWARDED_FOR') or request.META.get('REMOTE_ADDR', '')
    ua = request.META.get('HTTP_USER_AGENT', '')
    return ip, ua


@api_view(['POST'])
def register(request):
    data = request.data
    username = (data.get('username') or '').strip()
    password = data.get('password') or ''
    if not username or not password:
        return Result.error('用户名和密码必填')
    if User.objects.filter(username=username).exists():
        return Result.error('用户名已被占用')
    user = User.objects.create(
        username=username,
        password=hash_password(password),
        real_name=data.get('real_name') or username,
        phone=data.get('phone') or '',
        email=data.get('email') or '',
        gender=data.get('gender') or '',
        campus=data.get('campus') or '',
        avatar=data.get('avatar') or '',
        role='user',
        status=1,
    )
    return Result.success({'id': user.id, 'username': user.username}, '注册成功')


@api_view(['POST'])
def login(request):
    username = (request.data.get('username') or '').strip()
    password = request.data.get('password') or ''
    role = request.data.get('role') or 'user'
    ip, ua = _client_meta(request)

    if role == 'admin':
        admin = AdminUser.objects.filter(username=username).first()
        if not admin or not check_password(password, admin.password):
            _record_login(username, '失败', ip, ua)
            return Result.error('用户名或密码错误')
        from django.utils import timezone
        admin.last_login_time = timezone.now()
        admin.save(update_fields=['last_login_time'])
        _record_login(username, '成功', ip, ua)
        token = make_token(admin.id, admin.username, 'admin')
        return Result.success({
            'token': token,
            'user': AdminUserSerializer(admin).data,
            'role': 'admin',
        }, '登录成功')

    user = User.objects.filter(username=username).first()
    if not user or not check_password(password, user.password):
        _record_login(username, '失败', ip, ua)
        return Result.error('用户名或密码错误')
    if user.status != 1:
        _record_login(username, '失败', ip, ua, user.id)
        return Result.error('账号已被禁用')
    _record_login(username, '成功', ip, ua, user.id)
    token = make_token(user.id, user.username, user.role)
    return Result.success({
        'token': token,
        'user': UserSerializer(user).data,
        'role': user.role,
    }, '登录成功')


@api_view(['POST'])
def forgot(request):
    username = (request.data.get('username') or '').strip()
    email = (request.data.get('email') or '').strip()
    if not username or not email:
        return Result.error('请填写用户名和邮箱')
    try:
        validate_email(email)
    except ValidationError:
        return Result.error('邮箱格式不正确')
    user = User.objects.filter(username=username, email=email).first()
    if not user:
        return Result.error('用户名与邮箱不匹配')
    old_password = user.password
    new_pwd = ''.join(random.choices(string.digits, k=6))
    user.password = hash_password(new_pwd)
    user.save(update_fields=['password'])
    try:
        send_mail(
            '【校园二手交易】密码重置',
            f'您的新密码为：{new_pwd}\n请登录后及时修改。',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )
    except Exception:
        user.password = old_password
        user.save(update_fields=['password'])
        return Result.error('邮件发送失败，请稍后重试')
    return Result.success(None, '新密码已发送到您的邮箱，请查收')


@api_view(['GET'])
def info(request):
    if not getattr(request.user, 'is_authenticated', False):
        raise AuthenticationFailed('请先登录')
    if request.user.role == 'admin':
        admin = AdminUser.objects.filter(id=request.user.id).first()
        if not admin:
            return Result.error('用户不存在')
        return Result.success(AdminUserSerializer(admin).data)
    user = User.objects.filter(id=request.user.id).first()
    if not user:
        return Result.error('用户不存在')
    return Result.success(UserSerializer(user).data)


@api_view(['PUT'])
def update(request):
    if not getattr(request.user, 'is_authenticated', False):
        raise AuthenticationFailed('请先登录')
    data = request.data
    if request.user.role == 'admin':
        admin = AdminUser.objects.filter(id=request.user.id).first()
        if not admin:
            return Result.error('用户不存在')
        for f in ('real_name', 'avatar'):
            if f in data:
                setattr(admin, f, data.get(f) or '')
        admin.save()
        return Result.success(AdminUserSerializer(admin).data, '修改成功')
    user = User.objects.filter(id=request.user.id).first()
    if not user:
        return Result.error('用户不存在')
    for f in ('real_name', 'phone', 'email', 'gender', 'campus', 'avatar'):
        if f in data:
            setattr(user, f, data.get(f) or '')
    user.save()
    return Result.success(UserSerializer(user).data, '修改成功')


@api_view(['PUT'])
def change_password(request):
    if not getattr(request.user, 'is_authenticated', False):
        raise AuthenticationFailed('请先登录')
    old = request.data.get('old_password') or ''
    new = request.data.get('new_password') or ''
    if not new:
        return Result.error('新密码不能为空')
    if request.user.role == 'admin':
        target = AdminUser.objects.filter(id=request.user.id).first()
    else:
        target = User.objects.filter(id=request.user.id).first()
    if not target:
        return Result.error('用户不存在')
    if not check_password(old, target.password):
        return Result.error('原密码错误')
    target.password = hash_password(new)
    target.save(update_fields=['password'])
    return Result.success(None, '密码修改成功')


@api_view(['GET'])
def user_list(request):
    _, err = guard_admin(request)
    if err:
        return err
    qs = User.objects.all().order_by('-id')
    keyword = request.GET.get('keyword')
    if keyword:
        qs = qs.filter(username__icontains=keyword)
    status_q = request.GET.get('status')
    if status_q not in (None, ''):
        qs = qs.filter(status=int(status_q))
    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    return Result.page(UserSerializer(records, many=True).data, total, page, size)


@api_view(['PUT'])
def toggle_status(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    user = User.objects.filter(id=pk).first()
    if not user:
        return Result.error('用户不存在')
    user.status = 0 if user.status == 1 else 1
    user.save(update_fields=['status'])
    return Result.success(None, '操作成功')


@api_view(['DELETE'])
def delete_user(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    User.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')


@api_view(['PUT'])
def admin_update_user(request, pk):
    """管理员编辑普通用户基本信息（不含密码）。"""
    _, err = guard_admin(request)
    if err:
        return err
    user = User.objects.filter(id=pk).first()
    if not user:
        return Result.error('用户不存在')
    data = request.data
    for f in ('real_name', 'phone', 'email', 'gender', 'campus', 'avatar'):
        if f in data:
            setattr(user, f, data.get(f) or '')
    if 'status' in data:
        try:
            user.status = int(data.get('status'))
        except (TypeError, ValueError):
            pass
    user.save()
    return Result.success(UserSerializer(user).data, '修改成功')


@api_view(['GET'])
def admin_user_detail(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    user = User.objects.filter(id=pk).first()
    if not user:
        return Result.error('用户不存在')
    return Result.success(UserSerializer(user).data)


@api_view(['GET'])
def admin_list(request):
    _, err = guard_admin(request)
    if err:
        return err
    qs = AdminUser.objects.all().order_by('-id')
    records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
    return Result.page(AdminUserSerializer(records, many=True).data, total, page, size)


@api_view(['POST'])
def admin_create(request):
    _, err = guard_admin(request)
    if err:
        return err
    data = request.data
    username = (data.get('username') or '').strip()
    password = data.get('password') or ''
    if not username or not password:
        return Result.error('用户名和密码必填')
    if AdminUser.objects.filter(username=username).exists():
        return Result.error('管理员已存在')
    admin = AdminUser.objects.create(
        username=username,
        password=hash_password(password),
        real_name=data.get('real_name') or username,
        avatar=data.get('avatar') or '',
    )
    return Result.success(AdminUserSerializer(admin).data, '新增成功')


@api_view(['DELETE'])
def admin_delete(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    AdminUser.objects.filter(id=pk).delete()
    return Result.success(None, '删除成功')


@api_view(['PUT'])
def admin_update(request, pk):
    """编辑管理员（仅 real_name / avatar）。"""
    _, err = guard_admin(request)
    if err:
        return err
    admin = AdminUser.objects.filter(id=pk).first()
    if not admin:
        return Result.error('管理员不存在')
    data = request.data
    for f in ('real_name', 'avatar'):
        if f in data:
            setattr(admin, f, data.get(f) or '')
    admin.save()
    return Result.success(AdminUserSerializer(admin).data, '修改成功')
