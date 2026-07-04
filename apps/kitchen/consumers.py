import json
from channels.generic.websocket import AsyncWebsocketConsumer

class KitchenConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add('kitchen', self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard('kitchen', self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        await self.channel_layer.group_send('kitchen', {
            'type': 'kitchen_update',
            'data': data,
        })

    async def kitchen_update(self, event):
        await self.send(text_data=json.dumps(event['data']))
