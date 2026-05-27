from django.db.models import Q
from django.utils import timezone
from rest_framework.decorators import api_view

from apps.common.authz import guard_admin, guard_login, guard_plain_user
from apps.common.pagination import paginate
from apps.common.result import Result
from apps.users.models import User
from .models import ForumPost, ForumReply


def _users(ids):
    return {
        u.id: {'name': u.real_name or u.username, 'avatar': u.avatar}
        for u in User.objects.filter(id__in=ids)
    }


def _post_payload(rows):
    user_map = _users({p.user_id for p in rows})
    return [{
        'id': p.id,
        'user_id': p.user_id,
        'user_name': user_map.get(p.user_id, {}).get('name', ''),
        'user_avatar': user_map.get(p.user_id, {}).get('avatar', ''),
        'title': p.title,
        'content': p.content,
        'post_type': p.post_type,
        'view_count': p.view_count,
        'reply_count': p.reply_count,
        'top': p.top,
        'status': p.status,
        'create_time': p.create_time,
        'update_time': p.update_time,
    } for p in rows]


def _reply_payload(rows):
    user_map = _users({r.user_id for r in rows})
    return [{
        'id': r.id,
        'post_id': r.post_id,
        'user_id': r.user_id,
        'user_name': user_map.get(r.user_id, {}).get('name', ''),
        'user_avatar': user_map.get(r.user_id, {}).get('avatar', ''),
        'content': r.content,
        'status': r.status,
        'create_time': r.create_time,
    } for r in rows]


@api_view(['GET', 'POST'])
def posts(request):
    if request.method == 'GET':
        u = guard_login(request)[0]
        is_admin = getattr(u, 'role', '') == 'admin'
        qs = ForumPost.objects.all() if is_admin else ForumPost.objects.filter(status=1)
        keyword = request.GET.get('keyword')
        if keyword:
            qs = qs.filter(Q(title__icontains=keyword) | Q(content__icontains=keyword))
        post_type = request.GET.get('post_type')
        if post_type:
            qs = qs.filter(post_type=post_type)
        status = request.GET.get('status')
        if is_admin and status not in (None, ''):
            qs = qs.filter(status=int(status))
        mine = request.GET.get('mine')
        if not is_admin and mine in ('1', 'true', 'yes'):
            u, err = guard_plain_user(request)
            if err:
                return err
            qs = ForumPost.objects.filter(user_id=u.id)
        qs = qs.order_by('-top', '-id')
        records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
        return Result.page(_post_payload(records), total, page, size)

    u, err = guard_plain_user(request)
    if err:
        return err
    title = (request.data.get('title') or '').strip()
    content = (request.data.get('content') or '').strip()
    post_type = request.data.get('post_type') or '交流'
    if not title or not content:
        return Result.error('标题和内容不能为空')
    if post_type not in ('求购', '急出', '交流'):
        return Result.error('帖子类型非法')
    post = ForumPost.objects.create(
        user_id=u.id,
        title=title,
        content=content,
        post_type=post_type,
        status=1,
        update_time=timezone.now(),
    )
    return Result.success(_post_payload([post])[0], '发布成功')


@api_view(['GET', 'PUT', 'DELETE'])
def post_detail(request, pk):
    if request.method == 'GET':
        u = guard_login(request)[0]
        is_admin = getattr(u, 'role', '') == 'admin'
        qs = ForumPost.objects.all() if is_admin else ForumPost.objects.filter(status=1)
        post = qs.filter(id=pk).first()
        if not post:
            return Result.error('帖子不存在')
        post.view_count = int(post.view_count or 0) + 1
        post.save(update_fields=['view_count'])
        reply_qs = ForumReply.objects.filter(post_id=pk)
        if not is_admin:
            reply_qs = reply_qs.filter(status=1)
        replies_data = _reply_payload(list(reply_qs.order_by('id')))
        data = _post_payload([post])[0]
        data['replies'] = replies_data
        return Result.success(data)

    u, err = guard_plain_user(request)
    if err:
        return err
    post = ForumPost.objects.filter(id=pk, user_id=u.id).first()
    if not post:
        return Result.error('帖子不存在或无权限')

    if request.method == 'DELETE':
        post.status = 0
        post.update_time = timezone.now()
        post.save(update_fields=['status', 'update_time'])
        return Result.success(None, '删除成功')

    title = (request.data.get('title') or '').strip()
    content = (request.data.get('content') or '').strip()
    post_type = request.data.get('post_type') or post.post_type
    if not title or not content:
        return Result.error('标题和内容不能为空')
    if post_type not in ('求购', '急出', '交流'):
        return Result.error('帖子类型非法')
    post.title = title
    post.content = content
    post.post_type = post_type
    post.update_time = timezone.now()
    post.save(update_fields=['title', 'content', 'post_type', 'update_time'])
    return Result.success(_post_payload([post])[0], '更新成功')


@api_view(['POST'])
def replies(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    post = ForumPost.objects.filter(id=pk, status=1).first()
    if not post:
        return Result.error('帖子不存在')
    content = (request.data.get('content') or '').strip()
    if not content:
        return Result.error('回复内容不能为空')
    reply = ForumReply.objects.create(post_id=pk, user_id=u.id, content=content, status=1)
    post.reply_count = int(post.reply_count or 0) + 1
    post.update_time = timezone.now()
    post.save(update_fields=['reply_count', 'update_time'])
    return Result.success(_reply_payload([reply])[0], '回复成功')


@api_view(['PUT'])
def admin_post_status(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    post = ForumPost.objects.filter(id=pk).first()
    if not post:
        return Result.error('帖子不存在')
    status = int(request.data.get('status') if request.data.get('status') is not None else 1)
    if status not in (0, 1):
        return Result.error('状态非法')
    post.status = status
    post.save(update_fields=['status'])
    return Result.success(None, '状态已更新')


@api_view(['PUT'])
def admin_post_top(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    post = ForumPost.objects.filter(id=pk).first()
    if not post:
        return Result.error('帖子不存在')
    top = 1 if request.data.get('top') else 0
    post.top = top
    post.save(update_fields=['top'])
    return Result.success(None, '置顶状态已更新')


@api_view(['PUT'])
def admin_reply_status(request, pk):
    _, err = guard_admin(request)
    if err:
        return err
    reply = ForumReply.objects.filter(id=pk).first()
    if not reply:
        return Result.error('回复不存在')
    status = int(request.data.get('status') if request.data.get('status') is not None else 1)
    if status not in (0, 1):
        return Result.error('状态非法')
    reply.status = status
    reply.save(update_fields=['status'])
    return Result.success(None, '状态已更新')
