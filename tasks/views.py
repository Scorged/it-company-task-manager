from django.shortcuts import render

from tasks.models import Task


def index(request):
    num_tasks = Task.objects.count()
    return render(request, "index.html", context={"num_tasks": num_tasks})
