from django.contrib import admin
from django.urls import include, path

from tasks.views import (
    TaskListView,
    index,
    MyTaskListView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", index, name="index"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("tasks/", TaskListView.as_view(), name="task-list"),
    path("my-tasks/", MyTaskListView.as_view(), name="my-tasks")
]
