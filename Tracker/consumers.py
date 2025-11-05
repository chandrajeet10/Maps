import json
from channels.generic.websocket import AsyncWebsocketConsumer
from django.contrib.auth.models import User
from django.utils.timezone import now
from asgiref.sync import sync_to_async
from .models import LiveLocation

class LocationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = 'live_locations'
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
        except json.JSONDecodeError:
            return

        user_id = data.get('user')
        latitude = data.get('latitude')
        longitude = data.get('longitude')

        if user_id is None or latitude is None or longitude is None:
            return

        # Save to DB
        await self.save_location(user_id, latitude, longitude)

        payload = {
            'user': user_id,
            'latitude': latitude,
            'longitude': longitude,
            'timestamp': now().isoformat()
        }

        # Broadcast
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'send_location',
                'data': payload
            }
        )

    async def send_location(self, event):
        await self.send(text_data=json.dumps(event['data']))

    @sync_to_async
    def save_location(self, user_id, lat, lon):
        # Ensure user exists (create a simple placeholder if not)
        user, _ = User.objects.get_or_create(id=user_id, defaults={{'username': f'user{user_id}'}})
        return LiveLocation.objects.create(user=user, latitude=lat, longitude=lon)
