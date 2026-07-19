from django.contrib import admin
from .models import Venue

# Register your models here.

@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'description', 'event', 'amount', 'time', 'status', 'is_active')
    # list_filter = ('status', 'is_active')
    # search_fields = ('name', 'address', 'description', 'event')
    