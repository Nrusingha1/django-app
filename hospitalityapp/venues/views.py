from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

from .models import Venue
from .serializers import VenueSerializer


# Create your views here.

@api_view(['GET'])
def venue_list(request):
    venues = Venue.objects.all()
    serializer = VenueSerializer(venues, many=True)
    return Response(serializer.data)

# @api_view(['POST'])
# def venue_create(request):
#     serializer = VenueSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def venue_create(request):
    serializer = VenueSerializer(data=request.data)
	
    if serializer.is_valid():
        venue = serializer.save()
        channel_layer = get_channel_layer()

        async_to_sync(channel_layer.group_send)(
            "venues",
            {
                "type": "venue_created",
                "venue": VenueSerializer(venue).data
            }
        )
		
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
        
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


