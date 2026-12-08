from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import TaskType, Task, Position, Worker


@admin.register(Worker)
class WorkerAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Additional info", {"fields": ("position",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Additional info", {"fields": ("first_name", "last_name", "position")}),
    )
    list_display = UserAdmin.list_display + ("position",)


admin.site.register(TaskType)
admin.site.register(Task)
admin.site.register(Position)