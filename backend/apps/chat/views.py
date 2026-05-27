from django.db.models import Q
from rest_framework.decorators import api_view

from apps.common.authz import guard_plain_user
from apps.common.pagination import paginate
from apps.common.result import Result
from apps.goods.models import Goods
from apps.users.models import User
from .models import ChatConversation, ChatMessage
from .services import create_message, conversation_goods_map, get_conversation_for_user


def _user_map(ids):
    return {
        u.id: {'name': u.real_name or u.username, 'avatar': u.avatar}
        for u in User.objects.filter(id__in=ids)
    }


def _conversation_payload(rows, uid):
    goods_map = conversation_goods_map(rows)
    user_ids = {c.buyer_id for c in rows} | {c.seller_id for c in rows}
    users = _user_map(user_ids)
    data = []
    for c in rows:
        peer_id = c.seller_id if c.buyer_id == uid else c.buyer_id
        peer = users.get(peer_id, {})
        goods = goods_map.get(c.goods_id, {})
        data.append({
            'id': c.id,
            'goods_id': c.goods_id,
            'goods_title': goods.get('title', ''),
            'goods_cover': goods.get('cover', ''),
            'buyer_id': c.buyer_id,
            'seller_id': c.seller_id,
            'peer_id': peer_id,
            'peer_name': peer.get('name', ''),
            'peer_avatar': peer.get('avatar', ''),
            'last_message': c.last_message or '',
            'last_time': c.last_time,
            'unread_count': c.buyer_unread if c.buyer_id == uid else c.seller_unread,
            'create_time': c.create_time,
        })
    return data


def _message_payload(rows):
    user_ids = {m.sender_id for m in rows} | {m.receiver_id for m in rows}
    users = _user_map(user_ids)
    return [{
        'id': m.id,
        'conversation_id': m.conversation_id,
        'sender_id': m.sender_id,
        'receiver_id': m.receiver_id,
        'sender_name': users.get(m.sender_id, {}).get('name', ''),
        'sender_avatar': users.get(m.sender_id, {}).get('avatar', ''),
        'content': m.content,
        'read_flag': m.read_flag,
        'create_time': m.create_time,
    } for m in rows]


@api_view(['GET', 'POST'])
def conversations(request):
    u, err = guard_plain_user(request)
    if err:
        return err
    if request.method == 'GET':
        qs = ChatConversation.objects.filter(Q(buyer_id=u.id) | Q(seller_id=u.id)).order_by('-last_time', '-id')
        records, total, page, size = paginate(qs, request.GET.get('page'), request.GET.get('size'))
        return Result.page(_conversation_payload(records, u.id), total, page, size)

    goods_id = int(request.data.get('goods_id') or 0)
    target_user_id = request.data.get('target_user_id')
    if not goods_id:
        return Result.error('商品编号不能为空')
    goods = Goods.objects.filter(id=goods_id).first()
    if not goods:
        return Result.error('商品不存在')

    if target_user_id and int(target_user_id) != goods.seller_id and u.id == goods.seller_id:
        buyer_id, seller_id = int(target_user_id), u.id
    else:
        buyer_id, seller_id = u.id, goods.seller_id
    if buyer_id == seller_id:
        return Result.error('不能和自己建立会话')

    conversation = ChatConversation.objects.filter(
        goods_id=goods.id, buyer_id=buyer_id, seller_id=seller_id
    ).first()
    if not conversation:
        conversation = ChatConversation.objects.create(
            goods_id=goods.id,
            buyer_id=buyer_id,
            seller_id=seller_id,
            last_message='',
        )
    return Result.success(_conversation_payload([conversation], u.id)[0], '会话已创建')


@api_view(['GET', 'POST'])
def messages(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    conversation = get_conversation_for_user(pk, u.id)
    if not conversation:
        return Result.error('会话不存在或无权限')
    if request.method == 'GET':
        qs = ChatMessage.objects.filter(conversation_id=pk).order_by('-id')[:100]
        rows = list(reversed(list(qs)))
        return Result.success(_message_payload(rows))

    content = (request.data.get('content') or '').strip()
    if not content:
        return Result.error('消息内容不能为空')
    msg = create_message(conversation, u.id, content)
    return Result.success(_message_payload([msg])[0], '发送成功')


@api_view(['POST'])
def mark_read(request, pk):
    u, err = guard_plain_user(request)
    if err:
        return err
    conversation = get_conversation_for_user(pk, u.id)
    if not conversation:
        return Result.error('会话不存在或无权限')
    ChatMessage.objects.filter(conversation_id=pk, receiver_id=u.id, read_flag=0).update(read_flag=1)
    if conversation.buyer_id == u.id:
        conversation.buyer_unread = 0
        conversation.save(update_fields=['buyer_unread'])
    else:
        conversation.seller_unread = 0
        conversation.save(update_fields=['seller_unread'])
    return Result.success(None, '已读成功')

