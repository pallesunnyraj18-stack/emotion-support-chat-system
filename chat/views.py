from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .forms import SignUpForm
from .models import Room, Resource, Message

class CustomLoginView(LoginView):
    template_name = "registration/login.html"
    redirect_authenticated_user = True

def home(request):
    featured_rooms = Room.objects.all()[:3]
    return render(request, "chat/home.html", {"featured_rooms": featured_rooms})

def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome to the community. Your account is ready.")
        return redirect("dashboard")
    return render(request, "registration/signup.html", {"form": form})

def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("home")

@login_required
def dashboard(request):
    rooms = Room.objects.all()
    recent_messages = Message.objects.filter(user=request.user).select_related("room")[:5]
    return render(request, "chat/dashboard.html", {"rooms": rooms, "recent_messages": recent_messages})

@login_required
def room_list(request):
    return render(request, "chat/rooms.html", {"rooms": Room.objects.all()})

@login_required
def room_detail(request, slug):
    room = get_object_or_404(Room, slug=slug)
    history = room.messages.select_related("user").order_by("-created_at")[:60]
    return render(request, "chat/room_detail.html", {"room": room, "history": reversed(list(history))})

@login_required
def resources(request):
    return render(request, "chat/resources.html", {"resources": Resource.objects.all()})
