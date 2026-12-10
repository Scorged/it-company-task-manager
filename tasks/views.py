from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic

from tasks.forms import (
    TaskForm,
)
from tasks.models import Task, Worker


def index(request):
    num_tasks = Task.objects.count()
    return render(request, "index.html", context={"num_tasks": num_tasks})


class TaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5
    ordering = ["-id"]


class MyTaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5

    def get_queryset(self):
        return Task.objects.filter(assignees=self.request.user).order_by("-id")


class TaskCreateView(LoginRequiredMixin, generic.CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("task-list")


class TaskUpdateView(
    LoginRequiredMixin, UserPassesTestMixin, generic.UpdateView
    ):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("task-list")

    def test_func(self):
        task = self.get_object()
        return (
            task.assignees.filter(pk=self.request.user.pk).exists()
            or self.request.user.is_staff
        )


class TaskDeleteView(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Task
    success_url = reverse_lazy("task-list")

    def test_func(self):
        return self.request.user.is_staff


class WorkerListView(LoginRequiredMixin, generic.ListView):
    model = Worker
    paginate_by = 5
    ordering = ["position__name", "username"]


class WorkerCreateView(LoginRequiredMixin, UserPassesTestMixin, generic.CreateView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("worker-list")

    def test_func(self):
        return self.request.user.is_staff


class WorkerUpdateView(LoginRequiredMixin, UserPassesTestMixin, generic.UpdateView):
    model = Worker
    fields = "__all__"
    success_url = reverse_lazy("worker-list")

    def test_func(self):
        return self.request.user.is_staff


class WorkerDeleteView(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Worker
    success_url = reverse_lazy("worker-list")

    def test_func(self):
        return self.request.user.is_staff
