from django.shortcuts import render
from .models import Message


def home(request):
    return render(request, "greetings/home.html")


def greet(request, name):
    return render(request, "greetings/greet.html", {"name": name})


def message_list(request):
    messages = Message.objects.all().order_by("id")
    return render(request, "greetings/message_list.html", {"messages": messages})
