from django.shortcuts import render


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def skills(request):
    return render(request, 'skills.html')

def projects(request):
    return render(request, 'projects.html')

def contact(request):
    return render(request, 'contact.html')
from .models import Project

def projects(request):
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})
