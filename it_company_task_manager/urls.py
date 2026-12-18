from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from tasks.views import (
    MyTaskListView,
    TaskCreateView,
    TaskDeleteView,
    TaskDetailView,
    TaskListView,
    TaskToggleCompletedView,
    TaskUpdateView,
    WorkerCreateView,
    WorkerDeleteView,
    WorkerDetailView,
    WorkerListView,
    WorkerUpdateView,
    index,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('tasks/', TaskListView.as_view(), name='task-list'),
    path('my-tasks/', MyTaskListView.as_view(), name='my-tasks'),
    path(
        'task/<int:pk>/update/',
        TaskUpdateView.as_view(),
        name='task-update'
    ),
    path(
        'task/<int:pk>/delete/',
        TaskDeleteView.as_view(),
        name='task-delete'
    ),
    path('task/create/', TaskCreateView.as_view(), name='task-create'),
    path('workers/', WorkerListView.as_view(), name='worker-list'),
    path('workers/create/', WorkerCreateView.as_view(), name='worker-create'),
    path(
        'workers/<int:pk>/update/',
        WorkerUpdateView.as_view(),
        name='worker-update'
    ),
    path(
        'workers/<int:pk>/delete/',
        WorkerDeleteView.as_view(),
        name='worker-delete'
    ),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path(
        'worker/<int:pk>/',
        WorkerDetailView.as_view(),
        name='worker-detail'
    ),
    path(
        'task/<int:pk>/toggle',
        TaskToggleCompletedView.as_view(),
        name='task-toggle'
    ),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
