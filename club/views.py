from django.shortcuts import render
from .models import Team

def home(request):
    teams = Team.objects.all()
    return render(request, "home.html", {"teams": teams})
