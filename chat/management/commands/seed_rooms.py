from django.core.management.base import BaseCommand
from chat.models import Room, Resource

class Command(BaseCommand):
    help = "Create starter community rooms and wellbeing resources."

    def handle(self, *args, **options):
        rooms = [
            ("Open Conversations", "A friendly place to talk about everyday life.", "💬", "violet"),
            ("Stress & Study", "Share study pressure, work stress and ways to cope.", "📚", "blue"),
            ("Daily Check-In", "Pause, reflect and share how your day is going.", "☀️", "peach"),
            ("Positive Moments", "Celebrate small wins and encouraging moments.", "✨", "green"),
            ("Just Listening", "A gentle space to listen and feel heard.", "🤍", "rose"),
        ]
        for name, description, icon, accent in rooms:
            Room.objects.get_or_create(name=name, defaults={"description": description, "icon": icon, "accent": accent})
        resources = [
            ("Try a mindful pause", "Mindfulness", "Take a comfortable breath, notice your surroundings and gently bring your attention back to the present.", "🌿"),
            ("Break a big task into small steps", "Study & Work", "Choose one small next action. A short, realistic step can make a difficult task feel more manageable.", "🧩"),
            ("Reach out to someone you trust", "Connection", "A short message to a trusted friend, family member or mentor can be a useful first step toward support.", "🤝"),
            ("Make room for rest", "Self-care", "Rest, hydration, movement and regular meals are simple foundations that can support everyday wellbeing.", "☁️"),
        ]
        for title, category, description, icon in resources:
            Resource.objects.get_or_create(title=title, defaults={"category": category, "description": description, "icon": icon})
        self.stdout.write(self.style.SUCCESS("Starter rooms and resources are ready."))
