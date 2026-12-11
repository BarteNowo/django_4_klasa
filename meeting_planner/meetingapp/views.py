from django.shortcuts import render, get_object_or_404
from .models import Meeting, Room

def welcome(request):
    return render(request, "website/welcome.html", {"num_meetings":Meeting.objects.count(), "meetings":Meeting.objects.all()})

def detail(request, id):
    meeting=Meeting.objects.get(pk=id)
    return render(request, "website/detail.html", {"meeting": meeting})

def rooms_list(request):
    room = Room.objects.all()
    return render(request, "website/rooms.html", {"rooms": room})