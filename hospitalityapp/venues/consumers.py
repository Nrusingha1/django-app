from channels.generic.websocket import AsyncWebsocketConsumer
import json

class VenueConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        print("WebSocket Connected")

        await self.channel_layer.group_add(
            "venues",
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        print("WebSocket Disconnected")

        await self.channel_layer.group_discard(
            "venues",
            self.channel_name
        )

    async def venue_created(self, event):
        print("📨 Sending:", event)

        await self.send(
            text_data=json.dumps(event["venue"])
        )