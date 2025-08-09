from django.contrib import admin
from .models import Room,Booking,Hotel
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_type', 'hotel', 'capacity', 'price', 'status')

admin.site.register(Room, RoomAdmin)
admin.site.register(Booking)
admin.site.register(Hotel)

