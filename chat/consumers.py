import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from .models import Room, Message

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_slug = self.scope["url_route"]["kwargs"]["slug"]
        self.group_name = f"room_{self.room_slug}"
        user = self.scope.get("user")
        if not user or user.is_anonymous:
            await self.close()
            return
        exists = await self.room_exists(self.room_slug)
        if not exists:
            await self.close()
            return
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self, "group_name"):
            await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def receive(self, text_data):
        try:
            payload = json.loads(text_data)
            content = str(payload.get("message", "")).strip()
        except (ValueError, TypeError):
            return
        if not content or len(content) > 1200:
            return
        user = self.scope["user"]
        await self.save_message(self.room_slug, user.id, content)
        await self.channel_layer.group_send(self.group_name, {
            "type": "chat_message",
            "message": content,
            "username": user.username,
        })

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "message": event["message"],
            "username": event["username"],
        }))

    @database_sync_to_async
    def room_exists(self, slug):
        return Room.objects.filter(slug=slug).exists()

    @database_sync_to_async
    def save_message(self, slug, user_id, content):
        room = Room.objects.get(slug=slug)
        Message.objects.create(room=room, user_id=user_id, content=content)
