# 🎓 Student Directory — Django Full Stack Demo

A complete working Django application demonstrating Full Stack Web Development
concepts for engineering students with a .NET background.

## Quick Start (3 Steps)

```bash
# Step 1 — Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Step 2 — Install & setup
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata students/fixtures/sample_data.json

# Step 3 — Run
python manage.py runserver
```

Then open → **http://127.0.0.1:8000/**

## Admin Panel
```bash
python manage.py createsuperuser
# then open → http://127.0.0.1:8000/admin/
```

## Run Tests
```bash
python manage.py test --verbosity=2
```

## Features Demonstrated
- ✅ Full CRUD (Create, Read, Update, Delete)
- ✅ Search and Filter
- ✅ Form Validation
- ✅ Flash Messages (Session-based)
- ✅ Foreign Key Relationships
- ✅ Auto Admin Panel
- ✅ URL Routing
- ✅ Template Inheritance with Bootstrap 5
- ✅ Unit Tests

## Stack
| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Backend | Django 4.2 |
| Frontend | Bootstrap 5 + Django Templates |
| Database | SQLite (dev) → PostgreSQL (prod) |
| ORM | Django ORM |

See **REFERENCE.md** for complete documentation.
