from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Room", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=90, unique=True)),
            ("slug", models.SlugField(blank=True, max_length=110, unique=True)),
            ("description", models.CharField(max_length=240)),
            ("icon", models.CharField(default="💬", max_length=12)),
            ("accent", models.CharField(default="violet", max_length=24)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
        ], options={"ordering": ["name"]}),
        migrations.CreateModel(name="Resource", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("title", models.CharField(max_length=120)),
            ("category", models.CharField(default="Wellbeing", max_length=60)),
            ("description", models.TextField()),
            ("action_label", models.CharField(blank=True, max_length=80)),
            ("action_url", models.URLField(blank=True)),
            ("icon", models.CharField(default="🌿", max_length=12)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
        ], options={"ordering": ["category", "title"]}),
        migrations.CreateModel(name="Message", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("content", models.CharField(max_length=1200)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("room", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="messages", to="chat.room")),
            ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
        ], options={"ordering": ["created_at"]}),
    ]
