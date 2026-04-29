# Full Stack Web Development with Python & Django
## Complete Reference Guide — Engineering Demo

---

## TABLE OF CONTENTS
1. [What is Full Stack?](#1-what-is-full-stack)
2. [Tool Comparison: Python vs .NET](#2-tool-comparison-python-vs-net)
3. [Environment Setup Commands](#3-environment-setup-commands)
4. [Project Structure Explained](#4-project-structure-explained)
5. [Django Key Commands](#5-django-key-commands)
6. [Database Schema & Commands](#6-database-schema--commands)
7. [Building the Student CRUD App](#7-building-the-student-crud-app)
8. [Running the Demo App](#8-running-the-demo-app)
9. [Testing Commands](#9-testing-commands)
10. [Production Deployment](#10-production-deployment)
11. [Quick Cheat Sheet](#11-quick-cheat-sheet)

---

## 1. WHAT IS FULL STACK?

```
┌─────────────────────────────────────────────────────────┐
│  LAYER 1 — FRONTEND  (What the user sees)               │
│  Browser → HTML + CSS + JavaScript + Bootstrap          │
│  Django  → Templates (Jinja2 syntax)                    │
├─────────────────────────────────────────────────────────┤
│  LAYER 2 — BACKEND   (Business Logic)                   │
│  Python  → Django Views, Forms, URL Routing             │
│  Pattern → MVT: Model → View → Template                 │
├─────────────────────────────────────────────────────────┤
│  LAYER 3 — DATABASE  (Persistent Storage)               │
│  Dev     → SQLite (zero setup, file-based)              │
│  Prod    → PostgreSQL / MySQL                           │
└─────────────────────────────────────────────────────────┘
```

### Request Lifecycle
```
Browser → HTTP Request → urls.py → views.py → models.py (DB)
                                                    ↓
Browser ← HTTP Response ← template.html ← views.py ←┘
```

---

## 2. TOOL COMPARISON: PYTHON vs .NET

| Layer | .NET Tool | Python Tool |
|---|---|---|
| Language | C# | Python 3.11+ |
| Backend Framework | ASP.NET Core | Django / FastAPI |
| Frontend Templates | Razor Pages (.cshtml) | Django Templates (.html + Jinja2) |
| CSS Framework | Bootstrap | Bootstrap (same!) |
| ORM | Entity Framework Core | Django ORM |
| Migrations | EF Core Migrations | Django Migrations |
| LINQ Queries | `.Where().OrderBy()` | `.filter().order_by()` |
| Package Manager | NuGet | pip |
| Env Manager | .NET SDK versioning | pyenv / venv |
| App Server | Kestrel | Gunicorn |
| Reverse Proxy | IIS / Nginx | Nginx |
| Admin Panel | Manual Scaffold | Auto-generated (Django Admin) |
| Unit Testing | xUnit / NUnit | pytest / Django TestCase |
| Config File | appsettings.json | settings.py / .env |
| Container | Docker (.NET image) | Docker (python:3.11-slim) |
| CI/CD | Azure DevOps | GitHub Actions |
| Cloud | Azure / AWS | AWS / GCP |
| IaC | Terraform / CDK (C#) | Terraform / CDK (Python) |
| Monitoring | App Insights / Datadog | Sentry / Datadog |

### ORM Comparison
```csharp
// Entity Framework Core (C#)
var students = context.Students
    .Where(s => s.Status == "active")
    .OrderByDescending(s => s.Enrolled)
    .ToList();
```
```python
# Django ORM (Python)
students = Student.objects.filter(
    status="active"
).order_by("-enrolled")
```

---

## 3. ENVIRONMENT SETUP COMMANDS

### Install Python (Windows)
```powershell
# Check current version
python --version

# Install via winget (Windows)
winget install Python.Python.3.11

# Verify
python --version
pip --version
```

### Install Python (Linux/macOS)
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip python3-venv -y

# macOS
brew install python

# Verify
python3 --version
pip3 --version
```

### Create Virtual Environment
```bash
# Navigate to your project folder
cd "C:\POC\Python Learning\20260327"   # Windows
cd /path/to/20260327                    # Linux/Mac

# Create virtual environment (isolates project packages)
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — Linux/macOS
source venv/bin/activate

# Your prompt changes to: (venv) C:\...>

# Deactivate when done
deactivate
```

### Install All Packages
```bash
# With venv activated:
pip install --upgrade pip
pip install -r requirements.txt

# OR install individually:
pip install django
pip install python-decouple
pip install pillow
pip install djangorestframework

# Check what's installed
pip list
pip show django
```

---

## 4. PROJECT STRUCTURE EXPLAINED

```
20260327/
│
├── REFERENCE.md              ← This file
├── README.md                 ← Quick start guide
├── requirements.txt          ← Like .csproj / packages.config
├── .env                      ← Secret keys, DB config (never commit to git)
├── .gitignore                ← Files git should ignore
├── manage.py                 ← Django command hub (like dotnet CLI)
├── db.sqlite3                ← SQLite database file (auto-created)
│
├── myproject/                ← Django project config
│   ├── __init__.py
│   ├── settings.py           ← App config (like appsettings.json)
│   ├── urls.py               ← Main URL routing (like Program.cs routes)
│   ├── wsgi.py               ← Production entry point
│   └── asgi.py               ← Async entry point
│
├── media/                    ← Uploaded files (student photos) — auto-created
│
├── students/                 ← Django App (like a C# project in a solution)
│   ├── __init__.py
│   ├── admin.py              ← Registers models in the auto admin panel
│   ├── apps.py               ← App metadata
│   ├── models.py             ← DB Models: Department, Course, Student
│   ├── views.py              ← CRUD views: list, detail, add, edit, delete
│   ├── forms.py              ← ModelForm (like Data Annotations / FluentValidation)
│   ├── urls.py               ← App-level URL routing (included in myproject/urls.py)
│   ├── tests.py              ← Unit tests (like xUnit test class)
│   ├── fixtures/
│   │   └── sample_data.json  ← Seed data: 4 depts, 6 courses, 12 students
│   ├── migrations/           ← DB migration files (like EF Core migrations)
│   │   └── 0001_initial.py
│   └── templates/
│       └── students/         ← Namespaced under app name (Django convention)
│           ├── base.html          ← Layout (like _Layout.cshtml)
│           ├── index.html         ← Student list with search & filter
│           ├── student_form.html  ← Shared Add / Edit form
│           ├── detail.html        ← Student profile page
│           └── confirm_delete.html ← Two-step delete confirmation
│
└── .github/
    └── workflows/
        └── ci.yml            ← GitHub Actions CI/CD pipeline
```

---

## 5. DJANGO KEY COMMANDS

```bash
# Create new project
django-admin startproject myproject .

# Create new app inside project
python manage.py startapp students

# Start development server (like dotnet run)
python manage.py runserver
python manage.py runserver 8080         # Custom port

# Django interactive shell (like C# REPL)
python manage.py shell

# Check for configuration errors
python manage.py check

# Collect static files for production
python manage.py collectstatic

# List all available manage.py commands
python manage.py help
```

---

## 6. DATABASE SCHEMA & COMMANDS

### DB Model Hierarchy
```
Department  (1)
    └── Course  (N)           ForeignKey → Department  (CASCADE delete)
            └── Student  (N)  ForeignKey → Course      (SET_NULL on delete)
```

### Department
| Column | Type | Notes |
|---|---|---|
| id | BigAutoField (PK) | auto |
| name | CharField(100) | unique |
| code | CharField(10) | unique, e.g. "CS" |
| description | TextField | optional |
| head_of_dept | CharField(100) | optional |
| created_at | DateTimeField | auto_now_add |

### Course
| Column | Type | Notes |
|---|---|---|
| id | BigAutoField (PK) | auto |
| department | ForeignKey → Department | CASCADE |
| name | CharField(150) | e.g. "B.Tech CS" |
| code | CharField(20) | unique, e.g. "BTCS" |
| duration_years | PositiveSmallIntegerField | choices: 1–4 |
| max_seats | PositiveIntegerField | default 60 |
| is_active | BooleanField | default True |
| created_at | DateTimeField | auto_now_add |

### Student
| Column | Type | Notes |
|---|---|---|
| id | BigAutoField (PK) | auto |
| name | CharField(150) | |
| email | EmailField | unique |
| phone | CharField(15) | optional |
| gender | CharField(1) | choices: M/F/O |
| date_of_birth | DateField | optional |
| photo | ImageField | upload_to="student_photos/", requires Pillow |
| roll_number | CharField(20) | unique, e.g. "CS2024001" |
| course | ForeignKey → Course | SET_NULL |
| year_of_study | PositiveSmallIntegerField | 1–4 |
| gpa | DecimalField(4,2) | optional |
| status | CharField(10) | choices: active/inactive/graduated/suspended |
| enrolled | DateField | default today |
| updated_at | DateTimeField | auto_now (auto-updates on save) |
| address | TextField | optional |
| city | CharField(100) | optional |
| state | CharField(100) | optional |

### Seed Data (fixtures/sample_data.json)
```
4 Departments : CS, EC, ME, DS
6 Courses     : BTCS, MTSE, BTEC, BTME, MSDS, BTAI
12 Students   : mix of active / inactive / graduated statuses
```

### DATABASE COMMANDS

```bash
# Step 1: Detect model changes → create migration file
python manage.py makemigrations
python manage.py makemigrations students  # Specific app

# Step 2: Apply migrations to database
python manage.py migrate

# View migration status
python manage.py showmigrations

# Preview the SQL that will be run
python manage.py sqlmigrate students 0001

# Reset everything (WARNING: deletes all data)
python manage.py flush

# Export all data to JSON
python manage.py dumpdata > backup.json

# Import data from JSON
python manage.py loaddata backup.json

# Open SQLite directly
sqlite3 db.sqlite3
.tables
.schema students_student
SELECT * FROM students_student;
.quit
```

### Django ORM Quick Reference (Shell)
```python
# Open shell first: python manage.py shell

from students.models import Student, Course

# CREATE
Student.objects.create(name="Ravi", email="ravi@test.com")

# READ ALL
Student.objects.all()

# READ with FILTER (like LINQ .Where)
Student.objects.filter(status="active")
Student.objects.filter(name__icontains="raj")    # LIKE '%raj%'
Student.objects.filter(course__name="CS")         # JOIN query

# READ ONE
Student.objects.get(id=1)
Student.objects.get(email="ravi@test.com")

# UPDATE
s = Student.objects.get(id=1)
s.status = "graduated"
s.save()

# DELETE
Student.objects.get(id=1).delete()
Student.objects.filter(status="inactive").delete()

# COUNT & AGGREGATE
Student.objects.count()
Student.objects.filter(status="active").count()

# ORDER BY (like .OrderBy / .OrderByDescending)
Student.objects.order_by("name")          # ASC
Student.objects.order_by("-enrolled")     # DESC (minus = descending)

# SEARCH across multiple fields (Q objects = like || in LINQ)
from django.db.models import Q
Student.objects.filter(Q(name__icontains="r") | Q(email__icontains="r"))

# Exit shell
exit()
```

---

## 7. BUILDING THE STUDENT CRUD APP

This section documents every file created to implement List / Add / Edit / Delete
for the `students` app using the Django MVT pattern.

### Order of operations
```
startproject → startapp → models.py → INSTALLED_APPS → makemigrations
→ migrate → fixtures → loaddata → urls.py → forms.py → views.py → templates → admin.py
```

---

### Step 0 — Create project and app (one-time)
```bash
# Create the Django project (generates myproject/ folder + manage.py)
django-admin startproject myproject .

# Create the students app (generates students/ folder with boilerplate files)
python manage.py startapp students
```

---

### Step 1 — Register the app in settings.py
```python
# myproject/settings.py
INSTALLED_APPS = [
    ...
    "students",   # ← add this
]

# Media files (uploaded photos)
MEDIA_URL  = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Suppress warnings for auto primary key
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Use session-based flash messages
MESSAGE_STORAGE = "django.contrib.messages.storage.session.SessionStorage"
```

---

### Step 2 — Define Models (students/models.py)

Models are Python classes — each class becomes a database table.
EF Core equivalent: Entity classes with `DbSet<T>` in `DbContext`.

```python
from django.db import models
from django.utils import timezone


class Department(models.Model):
    name         = models.CharField(max_length=100, unique=True)   # e.g. "Computer Science"
    code         = models.CharField(max_length=10,  unique=True)   # e.g. "CS"
    description  = models.TextField(blank=True)
    head_of_dept = models.CharField(max_length=100, blank=True)
    created_at   = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.code} — {self.name}"


class Course(models.Model):
    DURATION_CHOICES = [(1,"1 Year"),(2,"2 Years"),(3,"3 Years"),(4,"4 Years")]

    department     = models.ForeignKey(Department, on_delete=models.CASCADE,
                                       related_name="courses")
    name           = models.CharField(max_length=150)
    code           = models.CharField(max_length=20, unique=True)
    duration_years = models.PositiveSmallIntegerField(choices=DURATION_CHOICES, default=4)
    max_seats      = models.PositiveIntegerField(default=60)
    is_active      = models.BooleanField(default=True)
    created_at     = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} — {self.name}"


class Student(models.Model):
    STATUS_CHOICES = [("active","Active"),("inactive","Inactive"),
                      ("graduated","Graduated"),("suspended","Suspended")]
    GENDER_CHOICES = [("M","Male"),("F","Female"),("O","Other")]

    # Personal
    name          = models.CharField(max_length=150)
    email         = models.EmailField(unique=True)
    phone         = models.CharField(max_length=15, blank=True)
    gender        = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    photo         = models.ImageField(upload_to="student_photos/", null=True, blank=True)

    # Academic
    roll_number   = models.CharField(max_length=20, unique=True)   # e.g. "CS2024001"
    course        = models.ForeignKey(Course, on_delete=models.SET_NULL,
                                      null=True, blank=True, related_name="students")
    year_of_study = models.PositiveSmallIntegerField(default=1)
    gpa           = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)

    # Status & dates
    status     = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    enrolled   = models.DateField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)               # auto-updates on every save

    # Address
    address = models.TextField(blank=True)
    city    = models.CharField(max_length=100, blank=True)
    state   = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.roll_number} — {self.name}"

    @property
    def age(self):
        if self.date_of_birth:
            today = timezone.now().date()
            b = self.date_of_birth
            return today.year - b.year - ((today.month, today.day) < (b.month, b.day))
        return None
```

> **Key field options** (same ideas as EF Core Data Annotations):
> | Django | EF Core / SQL | Meaning |
> |---|---|---|
> | `unique=True` | `[Index(IsUnique=true)]` | UNIQUE constraint |
> | `blank=True` | `[Required]` absent | Field not required in forms |
> | `null=True` | `.IsRequired(false)` | Allow NULL in DB |
> | `auto_now_add=True` | `[DatabaseGenerated(DatabaseGeneratedOption.Identity)]` | Set once on INSERT |
> | `auto_now=True` | `[DatabaseGenerated(DatabaseGeneratedOption.Computed)]` | Update on every save |
> | `on_delete=CASCADE` | `.OnDelete(DeleteBehavior.Cascade)` | Delete children when parent deleted |
> | `on_delete=SET_NULL` | `.OnDelete(DeleteBehavior.SetNull)` | Nullify FK when parent deleted |
> | `related_name="students"` | Navigation property name | Reverse traversal: `course.students.all()` |

---

### Step 3 — Create Seed Fixture (students/fixtures/sample_data.json)

Fixtures are JSON files that pre-populate the DB.
EF Core equivalent: `HasData()` in `OnModelCreating`, or a seed migration.

```bash
# Create the fixtures directory inside the app
mkdir students/fixtures
```

The JSON format — one object per row, using model label + pk + fields:
```json
[
  {
    "model": "students.department",
    "pk": 1,
    "fields": {
      "name": "Computer Science",
      "code": "CS",
      "description": "Covers algorithms, software engineering, AI.",
      "head_of_dept": "Dr. Arjun Mehta",
      "created_at": "2020-06-01T00:00:00Z"
    }
  },
  {
    "model": "students.course",
    "pk": 1,
    "fields": {
      "department": 1,
      "name": "B.Tech Computer Science",
      "code": "BTCS",
      "duration_years": 4,
      "max_seats": 60,
      "is_active": true,
      "created_at": "2020-07-01T00:00:00Z"
    }
  },
  {
    "model": "students.student",
    "pk": 1,
    "fields": {
      "name": "Ravi Kumar",
      "email": "ravi.kumar@student.edu",
      "phone": "9876543210",
      "gender": "M",
      "date_of_birth": "2002-04-15",
      "photo": "",
      "roll_number": "CS2022001",
      "course": 1,
      "year_of_study": 3,
      "gpa": "8.75",
      "status": "active",
      "enrolled": "2022-08-01",
      "updated_at": "2026-03-28T00:00:00Z",
      "address": "12, MG Road",
      "city": "Bangalore",
      "state": "Karnataka"
    }
  }
]
```

> Rules for fixture JSON:
> - `"model"` = `"<app_label>.<model_name>"` in lowercase
> - `"pk"` = primary key value (integer for auto PK)
> - ForeignKey fields store the **pk of the related object** (not the object itself)
> - Load order matters: parent tables (Department) before child tables (Course → Student)
> - `null` fields can be omitted or set to `null`

Export existing data as a fixture:
```bash
python manage.py dumpdata students --indent 2 > students/fixtures/sample_data.json
```

---

### Step 4 — Run Migrations and Load Seed Data
```bash
# Detect model changes → generate migration file in students/migrations/
python manage.py makemigrations students

# Preview the SQL Django will execute (optional, educational)
python manage.py sqlmigrate students 0001

# Apply migrations → creates db.sqlite3 and all tables
python manage.py migrate

# Verify all migrations applied
python manage.py showmigrations

# Load fixture — inserts 4 depts + 6 courses + 12 students
python manage.py loaddata students/fixtures/sample_data.json

# Confirm data loaded (open Django shell)
python manage.py shell
>>> from students.models import Student
>>> Student.objects.count()   # should return 12
>>> exit()
```

---

### Step 5 — App-level URL routing (students/urls.py)
```python
# students/urls.py  — like RouteConfig in ASP.NET
from django.urls import path
from . import views

urlpatterns = [
    path("",               views.student_list,   name="student_list"),
    path("add/",           views.student_add,    name="student_add"),
    path("<int:pk>/",      views.student_detail, name="student_detail"),
    path("<int:pk>/edit/", views.student_edit,   name="student_edit"),
    path("<int:pk>/delete/", views.student_delete, name="student_delete"),
]
```

Wire it into the project-level URLs:
```python
# myproject/urls.py
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/",    admin.site.urls),
    path("students/", include("students.urls")),  # /students/* routes
    path("",          include("students.urls")),  # root → student list
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

### Step 6 — ModelForm (students/forms.py)
```python
# Like Data Annotations in C# — defines which fields render in HTML + validation
from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model  = Student
        fields = ["name", "email", "phone", "gender", "date_of_birth",
                  "roll_number", "course", "year_of_study", "gpa",
                  "status", "enrolled", "address", "city", "state", "photo"]
        widgets = {
            "name":   forms.TextInput(attrs={"class": "form-control"}),
            "email":  forms.EmailInput(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-select"}),
            # ... add class="form-control" to every field widget
        }
```

---

### Step 7 — CRUD Views (students/views.py)
```python
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Student
from .forms  import StudentForm

# LIST — with search (Q objects) and status filter
def student_list(request):
    query  = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")
    students = Student.objects.select_related("course__department")
    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(email__icontains=query)
        )
    if status:
        students = students.filter(status=status)
    return render(request, "students/index.html", {"students": students})

# DETAIL — safe lookup, 404 if not found
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, "students/detail.html", {"student": student})

# ADD — GET shows blank form, POST validates & saves (PRG pattern)
def student_add(request):
    form = StudentForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        student = form.save()
        messages.success(request, f"Student '{student.name}' added.")
        return redirect("student_list")
    return render(request, "students/student_form.html", {"form": form, "action": "Add"})

# EDIT — pre-populate form with existing instance
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, request.FILES or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, "Updated.")
        return redirect("student_detail", pk=student.pk)
    return render(request, "students/student_form.html", {"form": form, "action": "Edit", "student": student})

# DELETE — GET shows confirm page, POST deletes
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Deleted.")
        return redirect("student_list")
    return render(request, "students/confirm_delete.html", {"student": student})
```

> **PRG pattern** = Post / Redirect / Get — prevents double-submit on browser refresh.
> EF Core equivalent: return `RedirectToAction("Index")` after a successful POST.

---

### Step 8 — Templates (students/templates/students/)

Django looks for templates inside `<app>/templates/` when `APP_DIRS = True`.
Namespacing under a subfolder named after the app (`students/`) prevents collisions
across apps — same as placing Razor views in `Views/Students/`.

| Template | Purpose |
|---|---|
| `base.html` | Shared layout: navbar, Bootstrap 5, flash messages block |
| `index.html` | Student list table with search bar + status filter |
| `student_form.html` | Shared Add / Edit form (3 sections: personal, academic, address) |
| `detail.html` | Read-only student profile (identity card + detail panels) |
| `confirm_delete.html` | Two-step delete confirmation page |

Key Django template tags used:
```django
{% extends "students/base.html" %}   {# inherit layout — like @Layout in Razor #}
{% block content %}...{% endblock %} {# fill named slot #}
{% url 'student_list' %}             {# reverse URL lookup — like @Url.Action() #}
{% url 'student_edit' student.pk %}  {# URL with PK argument #}
{% csrf_token %}                     {# CSRF protection — auto in Razor via AntiForgery #}
{% if messages %}...{% endif %}      {# flash messages — like TempData["msg"] #}
{{ student.name }}                   {# output variable — like @Model.Name #}
{{ student.get_gender_display }}     {# call choice display helper #}
{% for s in students %}...{% endfor %} {# loop — like @foreach in Razor #}
```

---

### Step 9 — Register models in admin.py
```python
# students/admin.py
from django.contrib import admin
from .models import Department, Course, Student

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display  = ["code", "name", "head_of_dept"]
    search_fields = ["name", "code"]

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "department", "duration_years", "is_active"]
    list_filter  = ["department", "is_active"]

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display  = ["roll_number", "name", "email", "course", "gpa", "status"]
    list_filter   = ["status", "course__department"]
    search_fields = ["name", "email", "roll_number"]
```

```bash
# Create a superuser to access /admin/
python manage.py createsuperuser
```

---

## 8. RUNNING THE DEMO APP

### First Time Setup
```bash
# 1. Navigate to project
cd "C:\POC\Python Learning\20260327"

# 2. Activate virtual environment
venv\Scripts\activate           # Windows
source venv/bin/activate        # Linux/Mac

# 3. Install dependencies (includes Django, Pillow for photo uploads, etc.)
pip install -r requirements.txt

# 4. Create the Django project and app (skip if already exists)
django-admin startproject myproject .
python manage.py startapp students

# 5. Write models in students/models.py
#    → Define Department, Course, Student classes (see Section 7 Step 2)

# 6. Register app in settings.py
#    → Add "students" to INSTALLED_APPS (see Section 7 Step 1)
#    → Add MEDIA_URL, MEDIA_ROOT, DEFAULT_AUTO_FIELD

# 7. Generate and apply migrations (creates db.sqlite3)
python manage.py makemigrations students
python manage.py migrate

# 8. Create fixtures directory and seed file
#    → mkdir students/fixtures
#    → Create students/fixtures/sample_data.json (see Section 7 Step 3)

# 9. Load sample data (4 depts, 6 courses, 12 students)
python manage.py loaddata students/fixtures/sample_data.json

# 10. Create admin user
python manage.py createsuperuser

# 11. Start server
python manage.py runserver
```

### URLs to Open in Browser
```
Home / Student List  →  http://127.0.0.1:8000/
Student List         →  http://127.0.0.1:8000/students/
Add Student          →  http://127.0.0.1:8000/students/add/
Student Detail       →  http://127.0.0.1:8000/students/<pk>/
Edit Student         →  http://127.0.0.1:8000/students/<pk>/edit/
Delete Student       →  http://127.0.0.1:8000/students/<pk>/delete/
Admin Panel          →  http://127.0.0.1:8000/admin/
```

---

## 9. TESTING COMMANDS

```bash
# Run all tests (like dotnet test)
python manage.py test

# Run tests for specific app
python manage.py test students

# Verbose output
python manage.py test --verbosity=2

# Run with pytest (install: pip install pytest pytest-django)
pytest

# With coverage report
pip install pytest-cov
pytest --cov=students --cov-report=html
# Open htmlcov/index.html in browser
```

---

## 10. PRODUCTION DEPLOYMENT

### Gunicorn (Production App Server = Kestrel equivalent)
```bash
pip install gunicorn

# Start production server
gunicorn myproject.wsgi:application --bind 0.0.0.0:8000

# With multiple workers
gunicorn myproject.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 4 \
    --timeout 120

# As background daemon
gunicorn myproject.wsgi:application --bind 0.0.0.0:8000 --daemon
```

### Docker
```bash
# Build image
docker build -t student-app .

# Run container
docker run -p 8000:8000 student-app

# Docker Compose (app + database)
docker-compose up -d
docker-compose logs -f web
docker-compose down
```

### Environment Variables for Production
```bash
# .env file (never commit to git)
DEBUG=False
SECRET_KEY=your-long-random-secret-key
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

---

## 11. QUICK CHEAT SHEET

| Task | Command |
|---|---|
| Start venv (Win) | `venv\Scripts\activate` |
| Start venv (Linux) | `source venv/bin/activate` |
| Install packages | `pip install -r requirements.txt` |
| Create migrations | `python manage.py makemigrations` |
| Apply migrations | `python manage.py migrate` |
| Check migration status | `python manage.py showmigrations` |
| Preview migration SQL | `python manage.py sqlmigrate students 0001` |
| Run server | `python manage.py runserver` |
| Django shell | `python manage.py shell` |
| Create admin user | `python manage.py createsuperuser` |
| Load seed data | `python manage.py loaddata students/fixtures/sample_data.json` |
| Run tests | `python manage.py test` |
| Check for config errors | `python manage.py check` |
| Collect static | `python manage.py collectstatic` |
| Export data | `python manage.py dumpdata > backup.json` |
| Import data | `python manage.py loaddata backup.json` |

---

## KEY CONCEPTS MAPPING

| Django Concept | .NET Equivalent | Description |
|---|---|---|
| `manage.py` | `dotnet` CLI | Project command hub |
| `settings.py` | `appsettings.json` | App configuration |
| `models.py` | EF Core Entity classes | Database table definitions |
| `views.py` | ASP.NET Controllers | Request/response handlers |
| `urls.py` | Route config in Program.cs | URL → view mapping |
| `include("app.urls")` | `MapControllerRoute` area | Mount sub-router into main router |
| `forms.py` | Data Annotations / FluentValidation | Input validation |
| `ModelForm` | Scaffold / Data Annotations | Auto-generate form from model |
| `form.is_valid()` | `ModelState.IsValid` | Server-side validation check |
| `form.save()` | `context.Add(entity); SaveChanges()` | Persist validated form to DB |
| `admin.py` | No equivalent | Auto-generated CRUD admin panel |
| `@admin.register(Model)` | No equivalent | Register model with admin |
| `migrations/` | EF Core migrations folder | DB schema change history |
| `templates/<app>/*.html` | `Views/<Controller>/*.cshtml` | HTML with dynamic data (namespaced) |
| `{% extends "base.html" %}` | `@{ Layout = "_Layout"; }` | Template inheritance |
| `{% block content %}` | `@RenderBody()` / `@section` | Named content slots |
| `makemigrations` | `dotnet ef migrations add` | Detect model changes |
| `migrate` | `dotnet ef database update` | Apply changes to DB |
| `loaddata` | Seed method in `DbContext` | Load fixture/seed data |
| `Django ORM` | Entity Framework Core | Python-to-SQL abstraction |
| `QuerySet` | `IQueryable<T>` | Lazy database query object |
| `select_related("course__department")` | `.Include(s => s.Course).ThenInclude(c => c.Dept)` | Eager load FK relations |
| `Q(name__icontains="x") \| Q(...)` | `.Where(x => x.Name.Contains("") \|\| ...)` | Multi-field OR search |
| `get_object_or_404()` | `FindAsync() + NotFound()` | Safe DB lookup (404 on miss) |
| `redirect("view_name")` | `RedirectToAction("Index")` | PRG pattern redirect |
| `{% url 'name' %}` | `@Url.Action("name")` | Reverse URL lookup |
| `{% url 'name' pk %}` | `@Url.Action("name", new { id = pk })` | URL with route param |
| `{{ variable }}` | `@Model.Property` | Template variable output |
| `{{ obj.get_field_display }}` | `enum.GetDescription()` / display attr | Choice field human label |
| `{% for x in y %}` | `@foreach (var x in y)` | Template loop |
| `{% csrf_token %}` | `@Html.AntiForgeryToken()` | CSRF protection in forms |
| `messages.success()` | `TempData["msg"]` | Flash messages |
| `MEDIA_URL / MEDIA_ROOT` | `wwwroot` / `StaticFiles` | Serve uploaded files in dev |
| `request.session` | `HttpContext.Session` | Session storage |
| `request.user` | `User.Identity` | Current logged-in user |
| `reverse('name')` | `Url.Action("name")` | Generate URL from name (in Python code) |

---

*Generated for: Python Full Stack Demo — Engineering Students*
*Stack: Python 3.11 · Django 4.2 · SQLite → PostgreSQL · Bootstrap 5*
