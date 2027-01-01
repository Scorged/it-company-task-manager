from datetime import date

from django.test import TestCase
from django.urls import reverse

from tasks.models import Task, TaskType, Worker


class TaskListAccessTests(TestCase):
    def test_login_required(self):
        response = self.client.get(reverse("task-list"))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('task-list')}",
        )

    def test_logged_in_user_can_open_task_list(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
        )
        self.client.force_login(worker)
        response = self.client.get(reverse("task-list"))
        self.assertEqual(response.status_code, 200)


class SearchTests(TestCase):
    def test_search_task_by_name(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_passsword",
        )

        task_type = TaskType.objects.create(name="Feature")

        task = Task.objects.create(
            name="Fix dashboard",
            description="Fix layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        other_task = Task.objects.create(
            name="Write documentation",
            description="documentaton",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.MEDIUM,
        )
        self.client.force_login(worker)
        response = self.client.get(
            reverse("task-list"),
            {"name": "DASHBOARD"},
        )
        results = response.context["task_list"]
        self.assertIn(task, results)
        self.assertNotIn(other_task, results)

    def test_search_worker_by_name(self):
        first_worker = Worker.objects.create_user(
            username="user",
            password="test_password",
            first_name="Alex",
            last_name="test_last",
        )
        second_worker = Worker.objects.create_user(
            username="user1",
            password="test_password",
            first_name="Anna",
            last_name="test-last",
        )
        self.client.force_login(first_worker)
        response = self.client.get(reverse("worker-list"), {"name": "alex"})
        results = response.context["worker_list"]
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)

    def test_search_worker_by_full_name(self):
        first_worker = Worker.objects.create_user(
            username="user",
            password="test_password",
            first_name="Alex",
            last_name="Smith",
        )
        second_worker = Worker.objects.create_user(
            username="user1",
            password="test_password",
            first_name="Alex",
            last_name="Willow",
        )
        self.client.force_login(first_worker)
        response = self.client.get(
            reverse("worker-list"),
            {"name": "alex smith"}
        )
        results = response.context["worker_list"]
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)

    def test_search_worker_by_username(self):
        first_worker = Worker.objects.create_user(
            username="alex_dev",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        second_worker = Worker.objects.create_user(
            username="anna_qa",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        self.client.force_login(first_worker)
        response = self.client.get(
            reverse("worker-list"),
            {"name": "alex_dev"},
        )
        results = response.context["worker_list"]
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)


class MyTaskListTests(TestCase):
    def test_show_only_my_assigned_tasks(self):
        first_worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        second_worker = Worker.objects.create_user(
            username="test2",
            password="test_password",
            first_name="test_first",
            last_name="test-last",
        )
        task_type = TaskType.objects.create(name="Feature")
        task = Task.objects.create(
            name="Fix dashboard",
            description="Fix layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        task.assignees.add(first_worker)

        other_task = Task.objects.create(
            name="Write documentation",
            description="documentaton",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.MEDIUM,
        )
        other_task.assignees.add(second_worker)
        self.client.force_login(first_worker)
        response = self.client.get(reverse("my-tasks"))
        results = response.context["task_list"]

        self.assertIn(task, results)
        self.assertNotIn(other_task, results)


class TaskCreateTests(TestCase):
    def test_create_task(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        task_type = TaskType.objects.create(name="Feature")
        self.client.force_login(worker)

        data = {
            "name": "Fix dashboard",
            "task_type": task_type.pk,
            "description": "test_description",
            "deadline": "2026-12-17",
            "priority": Task.Priority.HIGH,
        }
        response = self.client.post(
            reverse("task-create"),
            data,
        )
        Task.objects.filter(name="Fix dashboard").exists()
        self.assertTrue(Task.objects.filter(name="Fix dashboard").exists())
        self.assertRedirects(response, reverse("task-list"))

    def test_create_task_with_empty_data(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        self.client.force_login(worker)

        data = {}

        response = self.client.post(
            reverse("task-create"),
            data,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn("name", response.context["form"].errors)
        self.assertFalse(Task.objects.exists())


class TaskUpdateTests(TestCase):
    def test_update_task(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        task_type = TaskType.objects.create(name="Feature")

        task = Task.objects.create(
            name="Fix dashboard",
            description="Fix layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        data = {
            "name": "Update dashboard",
            "description": "update this dashboard to new style",
            "deadline": "2026-12-17",
            "task_type": task_type.pk,
            "assignees": [worker.pk],
            "priority": Task.Priority.HIGH,
        }
        self.client.force_login(worker)
        task.assignees.add(worker)

        response = self.client.post(
            reverse("task-update", kwargs={"pk": task.pk}),
            data,
        )
        task.refresh_from_db()
        self.assertRedirects(
            response,
            reverse("task-list")
        )
        self.assertEqual(task.name, "Update dashboard")


class ToggleTests(TestCase):
    def test_toggle_task_completed(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        task_type = TaskType.objects.create(name="Feature")

        task = Task.objects.create(
            name="Fix dashboard",
            description="Fix layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        task.assignees.add(worker)
        self.client.force_login(worker)

        self.client.post(reverse("task-toggle", kwargs={"pk": task.pk}))
        task.refresh_from_db()
        self.assertTrue(task.is_completed)

        self.client.post(reverse("task-toggle", kwargs={"pk": task.pk}))
        task.refresh_from_db()
        self.assertFalse(task.is_completed)


class TaskDeleteTests(TestCase):
    def test_delete_task(self):
        admin = Worker.objects.create_superuser(
            username="test",
            email="test_email",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        task_type = TaskType.objects.create(name="Feature")

        task = Task.objects.create(
            name="Fix dashboard",
            description="Fix layout",
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )

        self.client.force_login(admin)
        response = self.client.post(
            reverse("task-delete", kwargs={"pk": task.pk}),
        )
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())
        self.assertRedirects(response, reverse("task-list"))


class PaginationTests(TestCase):
    def test_task_list_pagination(self):
        worker = Worker.objects.create_user(
            username="test",
            password="test_password",
            first_name="test_first",
            last_name="test_last",
        )
        task_type = TaskType.objects.create(name="Feature")

        for i in range(6):
            Task.objects.create(
                name=f"Task {i}",
                description="Test description",
                deadline=date(2026, 12, 17),
                task_type=task_type,
                priority=Task.Priority.HIGH,
            )

        self.client.force_login(worker)
        first_page = self.client.get(reverse("task-list"))
        second_page = self.client.get(
            reverse("task-list"),
            {"page": 2},
        )
        self.assertEqual(len(first_page.context["task_list"]), 5)
        self.assertEqual(len(second_page.context["task_list"]), 1)


class WorkerUpdateTests(TestCase):
    def test_update_worker(self):
        worker = Worker.objects.create_user(
            username="test",
            first_name="test_first",
        )
        self.client.force_login(worker)
        data = {"first_name": "Alexander"}
        response = self.client.post(
            reverse("worker-update", kwargs={"pk": worker.pk}),
            data,
        )
        worker.refresh_from_db()
        self.assertRedirects(
            response,
            reverse("worker-detail", kwargs={"pk": worker.pk}),
        )
        self.assertEqual(worker.first_name, "Alexander")


class WorkerCreateTests(TestCase):
    def test_create_worker(self):
        admin = Worker.objects.create_superuser(
            username="test",
            password="test_password",
            email="test_email",
            first_name="test_first",
            last_name="test_last",
        )

        data = {
            "username": "Alexman1",
            "password1": "123qweQWE",
            "password2": "123qweQWE",
            "first_name": "Alexander",
            "last_name": "Borsch",
        }
        self.client.force_login(admin)
        response = self.client.post(
            reverse("worker-create"),
            data,
        )
        created_worker = Worker.objects.get(username="Alexman1")
        self.assertEqual(created_worker.first_name, "Alexander")
        self.assertEqual(created_worker.last_name, "Borsch")
        self.assertRedirects(
            response,
            reverse("worker-list"))
