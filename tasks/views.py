from django.shortcuts import render


def index(request):
    return render(request, 'tasks/index.html', {
        'title': 'ToDo List',
        'description': 'Manage your daily tasks efficiently'
    })


def about(request):
    return render(request, 'tasks/about.html', {
        'title': 'About ToDo',
        'description': 'A simple task management application'
    })
