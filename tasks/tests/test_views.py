from datetime import date

from django.test import TestCase
from django.urls import reverse

from tasks.models import Task, TaskType, Worker


class TaskListAccessTests(TestCase):
    def test_login_required(self):
        response = self.client.get(reverse('task-list'))
        self.assertRedirects(
            response,
            f'{reverse('login')}?next={reverse('task-list')}',
        )

    def test_logged_in_user_can_open_task_list(self):
        worker = Worker.objects.create_user(
            username='test',
            password='test_password',
        )
        self.client.force_login(worker)
        response = self.client.get(reverse('task-list'))
        self.assertEqual(response.status_code, 200)


class SearchTests(TestCase):
    def test_search_task_by_name(self):
        worker = Worker.objects.create_user(
            username='test',
            password='test_passsword',
        )

        task_type = TaskType.objects.create(name='Feature')

        task = Task.objects.create(
            name='Fix dashboard',
            description='Fix layout',
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        other_task = Task.objects.create(
            name='Write documentation',
            description='documentaton',
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.MEDIUM,
        )
        self.client.force_login(worker)
        response = self.client.get(
            reverse('task-list'),
            {'name': 'DASHBOARD'},
        )
        results = response.context['task_list']
        self.assertIn(task, results)
        self.assertNotIn(other_task, results)

    def test_search_worker_by_name(self):
        first_worker = Worker.objects.create_user(
            username='user',
            password='test_password',
            first_name='Alex',
            last_name='test_last',
        )
        second_worker = Worker.objects.create_user(
            username='user1',
            password='test_password',
            first_name='Anna',
            last_name='test-last',
        )
        self.client.force_login(first_worker)
        response = self.client.get(reverse('worker-list'), {'name': 'alex'})
        results = response.context['worker_list']
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)

    def test_search_worker_by_full_name(self):
        first_worker = Worker.objects.create_user(
            username='user',
            password='test_password',
            first_name='Alex',
            last_name='Smith',
        )
        second_worker = Worker.objects.create_user(
            username='user1',
            password='test_password',
            first_name='Alex',
            last_name='Willow',
        )
        self.client.force_login(first_worker)
        response = self.client.get(reverse('worker-list'), {'name': 'alex smith'})
        results = response.context['worker_list']
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)

    def test_search_worker_by_username(self):
        first_worker = Worker.objects.create_user(
            username='alex_dev',
            password='test_password',
            first_name='test_first',
            last_name='test_last',
        )
        second_worker = Worker.objects.create_user(
            username='anna_qa',
            password='test_password',
            first_name='test_first',
            last_name='test_last',
        )
        self.client.force_login(first_worker)
        response = self.client.get(
            reverse('worker-list'),
            {'name': 'alex_dev'},
        )
        results = response.context['worker_list']
        self.assertIn(first_worker, results)
        self.assertNotIn(second_worker, results)


class MyTaskListTests(TestCase):
    def test_show_only_my_assigned_tasks(self):
        first_worker = Worker.objects.create_user(
            username='test',
            password='test_password',
            first_name='test_first',
            last_name='test_last',
        )
        second_worker = Worker.objects.create_user(
            username='test2',
            password='test_password',
            first_name='test_first',
            last_name='test-last',
        )
        task_type = TaskType.objects.create(name='Feature')
        task = Task.objects.create(
            name='Fix dashboard',
            description='Fix layout',
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.HIGH,
        )
        task.assignees.add(first_worker)

        other_task = Task.objects.create(
            name='Write documentation',
            description='documentaton',
            deadline=date(2026, 12, 17),
            task_type=task_type,
            priority=Task.Priority.MEDIUM,
        )
        other_task.assignees.add(second_worker)
        self.client.force_login(first_worker)
        response = self.client.get(reverse('my-tasks'))
        results = response.context['task_list']

        self.assertIn(task, results)
        self.assertNotIn(other_task, results)
