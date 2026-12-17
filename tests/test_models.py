from django.test import TestCase

from tasks.models import Position, TaskType, Worker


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
