from django.contrib import admin

from .models import LiveLocation

@admin.register(LiveLocation)
class LiveLocationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'latitude', 'longitude', 'timestamp')
    list_filter = ('user',)
    ordering = ('-timestamp',)

