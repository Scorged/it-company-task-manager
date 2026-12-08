from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views import generic

from tasks.models import Task


def index(request):
    num_tasks = Task.objects.count()
    return render(request, "index.html", context={"num_tasks": num_tasks})


class TaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5


class MyTaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5

    def get_queryset(self):
        return Task.objects.filter(assignees=self.request.user)