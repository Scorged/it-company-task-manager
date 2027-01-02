# IT Company Task Manager

IT Company Task Manager is a web application built with Django to help IT teams manage tasks and workers.

Workers can view their assigned tasks, track deadlines, update tasks, and edit their profiles. The application also provides a dashboard with task statistics and searchable lists of tasks and workers.

## Features

- Task creation, editing and deletion
- Worker creation, editing and deletion
- Search for tasks and workers
- Personal task lists
- Dashboard with company-wide task statistics
- Task priorities and deadline tracking
- Worker profile management

## Technologies

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap 5
- JavaScript
- Git


## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Scorged/it-company-task-manager.git
cd it-company-task-manager
```

### 2. Create a virtual environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Apply migrations

```powershell
py manage.py migrate
```

### 5. Create an administrator

```powershell
py manage.py createsuperuser
```

### 6. Run the server

```powershell
py manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Running Tests

```powershell
py manage.py test
```

## Code Quality

```powershell
py -m flake8 .
```

## Database Schema

![Database schema](docs/images/database-schema.png)

## Dashboard

![Dashboard](docs/images/dashboard.png)

## Tasks

![Tasks](docs/images/tasks.png)

## Workers

![Workers](docs/images/workers.png)
