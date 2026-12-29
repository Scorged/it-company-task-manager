from datetime import date

from django.db.models.deletion import ProtectedError
from django.test import TestCase

from tasks.models import Position, Task, TaskType, Worker


class ModelTests(TestCase):
    def test_position_str(self):
        position = Position.objects.create(name="test_position")
        self.assertEqual(str(position), "test_position")

    def test_worker_str(self):
        position = Position.objects.create(name="position")
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
            position=position,
        )
        self.assertEqual(
            str(worker),
            "test (test_first test_last)",
        )
        self.assertEqual(worker.position, position)

    def test_worker_str_without_name(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
        )
        self.assertEqual(str(worker), "test")

    def test_tasktype_str(self):
        tasktype = TaskType.objects.create(name="tasktype")
        self.assertEqual(str(tasktype), "tasktype")

    def test_task_str(self):
        task_type = TaskType.objects.create(name="test_task_type")
        priority_high = Task.Priority.HIGH
        task = Task.objects.create(
            name="test_name",
            description="test_description",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=priority_high,
        )
        self.assertEqual(str(task), "test_name")

    def test_task_is_not_completed_by_default(self):
        task_type = TaskType.objects.create(name="test_task_type")
        task = Task.objects.create(
            name="test_name",
            description="test_description",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        self.assertFalse(task.is_completed)

    def test_task_type_cannot_be_deleted_when_used(self):
        task_type = TaskType.objects.create(name="Bug")

        Task.objects.create(
            name="Fix dashboard",
            description="Fix dashboard layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )

        with self.assertRaises(ProtectedError):
            task_type.delete()

    def test_worker_set_null(self):
        position = Position.objects.create(name="developer")
        worker = Worker.objects.create_user(
            username="user_test",
            position=position,
        )
        position.delete()
        worker.refresh_from_db()
        self.assertIsNone(worker.position)
