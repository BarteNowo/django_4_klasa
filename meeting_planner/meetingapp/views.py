from django.shortcuts import render, get_object_or_404
from .models import Meeting

def welcome(request):
    return render(request, "website/welcome.html", {"num_meetings":Meeting.objects.count()})

def detail(request, id):
    meeting=Meeting.objects.get(pk=id)
    return render(request, "website/detail.html",{"meeting": meeting})