from django.db import transaction
from django.utils import timezone

from apps.goods.models import Goods
from .models import ChatConversation, ChatMessage


def get_conversation_for_user(conversation_id, user_id):
    return ChatConversation.objects.filter(
        id=conversation_id
    ).filter(buyer_id=user_id).first() or ChatConversation.objects.filter(
        id=conversation_id, seller_id=user_id
    ).first()


def create_message(conversation, sender_id, content):
    receiver_id = conversation.seller_id if sender_id == conversation.buyer_id else conversation.buyer_id
    with transaction.atomic():
        msg = ChatMessage.objects.create(
            conversation_id=conversation.id,
            sender_id=sender_id,
            receiver_id=receiver_id,
            content=content.strip(),
            read_flag=0,
        )
        update_fields = ['last_message', 'last_time']
        conversation.last_message = msg.content
        conversation.last_time = timezone.now()
        if receiver_id == conversation.buyer_id:
            conversation.buyer_unread = int(conversation.buyer_unread or 0) + 1
            update_fields.append('buyer_unread')
        else:
            conversation.seller_unread = int(conversation.seller_unread or 0) + 1
            update_fields.append('seller_unread')
        conversation.save(update_fields=update_fields)
    return msg


def conversation_goods_map(conversations):
    goods_ids = {c.goods_id for c in conversations}
    return {
        g.id: {'title': g.title, 'cover': g.cover}
        for g in Goods.objects.filter(id__in=goods_ids)
    }

