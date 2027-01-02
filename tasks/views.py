from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views import generic

from tasks.forms import (
    TaskForm,
    TaskSearchForm,
    WorkerCreationForm,
    WorkerProfileForm,
    WorkerSearchForm,
    WorkerUpdateForm,
)
from tasks.models import Task, Worker


def index(request):
    num_tasks = Task.objects.count()
    num_workers = Worker.objects.count()
    num_completed = Task.objects.filter(is_completed=True).count()
    num_in_progress = Task.objects.filter(is_completed=False).count()
    latest_tasks = Task.objects.select_related("task_type").order_by("-id")[:5]
    return render(
        request,
        "index.html",
        context={
            "num_tasks": num_tasks,
            "num_workers": num_workers,
            "num_completed": num_completed,
            "num_in_progress": num_in_progress,
            "latest_tasks": latest_tasks,
        },
    )


class TaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5

    def get_queryset(self):
        queryset = (
            Task.objects.select_related("task_type")
            .prefetch_related("assignees")
            .order_by("-id")
        )
        form = TaskSearchForm(self.request.GET)
        if form.is_valid():
            name = form.cleaned_data["name"]
            return queryset.filter(name__icontains=name)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_field"] = TaskSearchForm(
            initial={"name": self.request.GET.get("name", "")}
        )
        return context


class MyTaskListView(LoginRequiredMixin, generic.ListView):
    model = Task
    paginate_by = 5

    def get_queryset(self):
        queryset = Task.objects.filter(
            assignees=self.request.user
        ).order_by("-id")
        form = TaskSearchForm(self.request.GET)
        if form.is_valid():
            return queryset.filter(name__icontains=form.cleaned_data["name"])
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_field"] = TaskSearchForm(
            initial={"name": self.request.GET.get("name", "")}
        )
        return context


class TaskCreateView(LoginRequiredMixin, generic.CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("task-list")


class TaskUpdateView (
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.UpdateView,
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


class TaskDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.DeleteView,
):
    model = Task
    success_url = reverse_lazy("task-list")

    def test_func(self):
        return self.request.user.is_staff


class WorkerListView(LoginRequiredMixin, generic.ListView):
    model = Worker
    paginate_by = 5

    def get_queryset(self):
        queryset = (
            Worker.objects.select_related("position")
            .prefetch_related("assigned_tasks")
            .order_by("position__name", "username")
        )
        form = WorkerSearchForm(self.request.GET)
        if form.is_valid():
            name = form.cleaned_data["name"]
            for word in name.split():
                queryset = queryset.filter(
                    Q(username__icontains=word)
                    | Q(first_name__icontains=word)
                    | Q(last_name__icontains=word)
                )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_field"] = WorkerSearchForm(
            initial={"name": self.request.GET.get("name", "")}
        )
        return context


class WorkerCreateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.CreateView,
):
    model = Worker
    form_class = WorkerCreationForm
    success_url = reverse_lazy("worker-list")

    def test_func(self):
        return self.request.user.is_staff


class WorkerUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.UpdateView,
):
    model = Worker

    def get_form_class(self):
        if self.request.user.is_staff:
            return WorkerUpdateForm
        return WorkerProfileForm

    def get_success_url(self):
        return reverse("worker-detail", kwargs={"pk": self.object.pk})

    def test_func(self):
        worker = self.get_object()
        return self.request.user.is_staff or self.request.user.pk == worker.pk


class WorkerDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.DeleteView,
):
    model = Worker
    success_url = reverse_lazy("worker-list")

    def test_func(self):
        return self.request.user.is_staff


class TaskDetailView(LoginRequiredMixin, generic.DetailView):
    model = Task


class WorkerDetailView(LoginRequiredMixin, generic.DetailView):
    model = Worker

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tasks = (
            self.object.assigned_tasks
            .select_related("task_type")
            .order_by("deadline")
        )
        context["tasks"] = tasks
        context["total"] = tasks.count()
        context["done"] = tasks.filter(is_completed=True).count()
        context["in_progress"] = tasks.filter(is_completed=False).count()
        return context


class TaskToggleCompletedView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    generic.View,
):
    def test_func(self):
        task = get_object_or_404(Task, pk=self.kwargs["pk"])
        return (
            task.assignees.filter(pk=self.request.user.pk).exists()
            or self.request.user.is_staff
        )

    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.is_completed = not task.is_completed
        task.save()
        return redirect("task-detail", pk=pk)
