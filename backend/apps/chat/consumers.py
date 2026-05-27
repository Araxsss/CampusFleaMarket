import json
from urllib.parse import parse_qs

import jwt
from asgiref.sync import sync_to_async
from channels.generic.websocket import AsyncJsonWebsocketConsumer
from django.conf import settings

from .models import ChatConversation
from .services import create_message, get_conversation_for_user
from .views import _message_payload


class ChatConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.conversation_id = int(self.scope['url_route']['kwargs']['conversation_id'])
        self.user_id = await self._auth_user_id()
        if not self.user_id:
            await self.close()
            return
        self.conversation = await sync_to_async(get_conversation_for_user)(self.conversation_id, self.user_id)
        if not self.conversation:
            await self.close()
            return
        self.group_name = f'chat_{self.conversation_id}'
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, 'group_name'):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive_json(self, content, **kwargs):
        text = (content.get('content') or '').strip()
        if not text:
            await self.send_json({'type': 'error', 'message': '消息内容不能为空'})
            return
        conversation = await sync_to_async(ChatConversation.objects.get)(id=self.conversation_id)
        msg = await sync_to_async(create_message)(conversation, self.user_id, text)
        payload = await sync_to_async(lambda: _message_payload([msg])[0])()
        await self.channel_layer.group_send(self.group_name, {'type': 'chat.message', 'message': payload})

    async def chat_message(self, event):
        await self.send_json({'type': 'message', 'data': event['message']})

    async def _auth_user_id(self):
        query = parse_qs(self.scope.get('query_string', b'').decode())
        token = (query.get('token') or [''])[0]
        if not token:
            return None
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        except jwt.PyJWTError:
            return None
        if payload.get('role') != 'user':
            return None
        return payload.get('uid')

