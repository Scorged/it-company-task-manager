from django.test import TestCase
from django.urls import reverse

from tasks.models import Worker


class TaskListAccessTests(TestCase):
    def test_login_required(self):
        response = self.client.get(reverse('task-list'))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('task-list')}",
        )

    def test_logged_in_user_can_open_task_list(self):
        worker = Worker.objects.create_user(
            username='test',
            password='test_password',
        )
        self.client.force_login(worker)
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, 200)
