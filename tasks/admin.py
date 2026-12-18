from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Position, Task, TaskType, Worker


@admin.register(Worker)
class WorkerAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Additional info', {'fields': ('position',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            'Additional info',
            {'fields': ('first_name', 'last_name', 'position')}
        ),
    )
    list_display = UserAdmin.list_display + ('position',)


@admin.register(TaskType)
class TaskTypeAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'description', 'deadline', 'is_completed', 'priority'
    )


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('name',)
