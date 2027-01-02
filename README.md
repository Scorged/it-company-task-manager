# IT Company Task Manager

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap_5-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

A Django web application for managing tasks and workers in an IT company. Team members create tasks, assign them to one or more workers, set a type, priority and deadline, and track progress. Access is controlled by roles: administrators (staff) manage workers and delete tasks, regular workers manage their own tasks and profile.

## Features

**Authentication and roles**
- Login and logout; every page except the login page requires sign-in.
- Two roles: **staff** (administrator) and **regular worker**. Permissions are enforced in the views, not only hidden in templates.
- Custom 403 page for forbidden actions.

**Tasks**
- List with pagination and case-insensitive search by name.
- Create, update and delete tasks; each task has a type, priority, deadline and any number of assignees.
- Task detail page with a one-click **Complete / Reopen** button.
- Delete confirmation page that warns when the task is not completed yet.
- "My tasks" page with only the tasks assigned to the current user (with search and pagination).

**Workers**
- List with pagination and search by username, first name or last name; several words are supported ("alex smith").
- Worker detail page with profile photo, position, statistics (total, done, in progress) and a table of assigned tasks.
- Profile photo upload (`ImageField`).
- Create, update and delete workers.

**Dashboard**
- Statistic cards: total tasks, completed, in progress, workers.
- Table with the five latest tasks.

## Roles and permissions

The **staff** flag is set in the admin panel (Workers, Permissions, Staff status). A superuser created with `createsuperuser` is staff automatically. Task types and positions are managed in the Django admin panel (`/admin/`).

## Technologies

- Python 3.12+ and Django (Developed with Python 3.14 and Django 6.1)
- SQLite
- Bootstrap 5 with the free [Soft UI Dashboard](https://www.creative-tim.com/product/soft-ui-dashboard) template (MIT license), Font Awesome icons
- django-crispy-forms with crispy-bootstrap5
- Pillow (image uploads)
- flake8 (code style checks)

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Scorged/it-company-task-manager.git
cd it-company-task-manager
```

### 2. Create and activate a virtual environment

Windows PowerShell

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

macOS or Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Create a `.env` file

Before starting the application, create a local `.env` file.
See `.env.example` for the expected environment variables.

### 4. Install dependencies and apply migrations

```bash
python -m pip install -r requirements.txt
python manage.py migrate
```

### 5. Create an administrator

All pages require sign-in, so create the first user:

```bash
python manage.py createsuperuser
```

### 6. Start the application

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in. Before adding tasks, create a few task types and positions in the admin panel at http://127.0.0.1:8000/admin/ (a task cannot be created without a type).

Uploaded profile photos are stored in the `media/` folder, which is created automatically and is not committed to Git.

## Tests and code quality

```bash
python manage.py test
python -m flake8 .
```

The test suite (23 tests) covers:
- models: `__str__` of every model, default values and the `on_delete` rules;
- access: the task list requires login;
- search: tasks by name, workers by name, full name and username;
- the "My tasks" filter and pagination;
- tasks: create (valid and empty form), update, delete and the complete/reopen toggle;
- workers: create and profile update.

The flake8 settings are in the `.flake8` file.

## Database schema

The main models are `Task`, `TaskType`, `Worker` and `Position`.

- `Worker` extends Django's `AbstractUser` and adds a `position` (optional foreign key) and a `profile_image`.
- A `Task` belongs to one `TaskType` and can be assigned to many workers (many-to-many through `assignees`).
- A `Position` can belong to many workers.
- `Task.task_type` uses `PROTECT`: a task type that is in use cannot be deleted.
- `Worker.position` uses `SET_NULL`: deleting a position leaves its workers without a position.

![Database schema](docs/images/database-schema.png)

## Screenshots

### Login

![Login](docs/images/login.png)

### Dashboard

![Dashboard](docs/images/dashboard.png)

### Tasks

![Tasks](docs/images/tasks.png)

### Task detail

![Task detail](docs/images/task-detail.png)

### Workers

![Workers](docs/images/workers.png)

### Worker detail

![Worker detail](docs/images/worker-detail.png)

### My Tasks
![My Tasks](docs/images/my-tasks.png)

### Create Task
![Create Task](docs/images/create-task.png)

### Edit Task
![Edit Task](docs/images/edit-task.png)

### Delete Task
![Delete Task](docs/images/delete-task.png)

### Create Worker
![Create Worker](docs/images/create-worker.png)

### Edit Worker
![Edit Worker](docs/images/edit-worker.png)

### Delete Worker
![Delete Worker](docs/images/delete-worker.png)

### Access Denied
![Access Denied](docs/images/no-permission.png)

## What I practiced

- Designing Django models and relationships (foreign key and many-to-many) and choosing `on_delete` rules
- A custom user model based on `AbstractUser`, with image uploads
- Class-based views, forms, search and pagination
- Role-based permissions with `LoginRequiredMixin` and `UserPassesTestMixin`
- Query optimization with `select_related` and `prefetch_related`
- Integrating a ready-made HTML template into Django templates
- Writing tests for models and views
- Git workflow: feature branch, meaningful commits, pull request

## About Me

This is my first Django project created as part of my web development learning journey.

**Nazarii Baziv**

- GitHub: [@Scorged](https://github.com/Scorged)
- Email: [bazivnazara@gmail.com](mailto:bazivnazara@gmail.com)
