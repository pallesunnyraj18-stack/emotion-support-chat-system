from django.contrib import admin
from .models import Room, Message, Resource

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "accent", "created_at")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "description")

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("user", "room", "created_at")
    list_filter = ("room", "created_at")
    search_fields = ("content", "user__username")
    readonly_fields = ("created_at",)

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "created_at")
    search_fields = ("title", "description")
