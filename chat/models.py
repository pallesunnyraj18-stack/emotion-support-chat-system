from django.conf import settings
from django.db import models
from django.utils.text import slugify

class Room(models.Model):
    name = models.CharField(max_length=90, unique=True)
    slug = models.SlugField(max_length=110, unique=True, blank=True)
    description = models.CharField(max_length=240)
    icon = models.CharField(max_length=12, default="💬")
    accent = models.CharField(max_length=24, default="violet")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class Message(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="messages")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.CharField(max_length=1200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"{self.user}: {self.content[:45]}"

class Resource(models.Model):
    title = models.CharField(max_length=120)
    category = models.CharField(max_length=60, default="Wellbeing")
    description = models.TextField()
    action_label = models.CharField(max_length=80, blank=True)
    action_url = models.URLField(blank=True)
    icon = models.CharField(max_length=12, default="🌿")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category", "title"]

    def __str__(self):
        return self.title
