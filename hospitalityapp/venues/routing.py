from django.urls import re_path
from .consumers import VenueConsumer

websocket_urlpatterns = [
    re_path(r"ws/venues/$", VenueConsumer.as_asgi()),
]