"""
DATABASE LAYER — database.py
.NET Equivalent: DbContext (EF Core) + Repository pattern

Handles all SQLite operations.
Python's sqlite3 is built-in — no install needed.
"""

import sqlite3
import os

# Path to SQLite database file (auto-created on first run)
# .NET Equivalent: connection string in appsettings.json
DB_PATH = os.path.join(os.path.dirname(__file__), "students.db")


def get_connection():
    """
    Open a database connection.
    .NET Equivalent: context = new AppDbContext()

    Row factory makes rows behave like dicts → row['name'] instead of row[1]
    """
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Access columns by name, like EF Core entities
    conn.execute("PRAGMA foreign_keys = ON")  # Enforce FK constraints
    return conn


def init_db():
    """
    Create tables if they don't exist.
    .NET Equivalent: dotnet ef database update (EF Core migrations)

    Called once at app startup.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # ── courses table ─────────────────────────────────────────────
    # .NET Equivalent: public DbSet<Course> Courses { get; set; }
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS courses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            code        TEXT    NOT NULL UNIQUE,
            description TEXT    DEFAULT '',
            created_at  TEXT    DEFAULT (datetime('now'))
        )
    """
    )

    # ── students table ────────────────────────────────────────────
    # .NET Equivalent: public DbSet<Student> Students { get; set; }
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            name       TEXT    NOT NULL,
            email      TEXT    NOT NULL UNIQUE,
            phone      TEXT    DEFAULT '',
            course_id  INTEGER REFERENCES courses(id) ON DELETE SET NULL,
            status     TEXT    DEFAULT 'active'
                               CHECK(status IN ('active','inactive','graduated')),
            enrolled   TEXT    DEFAULT (date('now')),
            updated_at TEXT    DEFAULT (datetime('now'))
        )
    """
    )

    conn.commit()
    conn.close()
    print("✅  Database initialised →", DB_PATH)


def seed_db():
    """
    Insert sample data for demo purposes.
    .NET Equivalent: HasData() in OnModelCreating / seed migration

    Only runs if tables are empty.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Only seed if no data exists
    if cursor.execute("SELECT COUNT(*) FROM courses").fetchone()[0] > 0:
        conn.close()
        return

    # Insert courses
    courses = [
        (
            "Computer Science",
            "CS101",
            "Core programming, algorithms and data structures",
        ),
        (
            "Artificial Intelligence",
            "AI201",
            "ML, neural networks and NLP fundamentals",
        ),
        ("Full Stack Web Dev", "FS301", "Python, Django, React, REST APIs"),
        ("Data Science", "DS401", "Statistics, pandas, matplotlib, scikit-learn"),
    ]
    cursor.executemany(
        "INSERT INTO courses (name, code, description) VALUES (?, ?, ?)", courses
    )

    # Insert students
    students = [
        ("Ravi Kumar", "ravi@example.com", "9999100001", 1, "active"),
        ("Priya Sharma", "priya@example.com", "9999100002", 2, "active"),
        ("Ajay Singh", "ajay@example.com", "9999100003", 3, "active"),
        ("Meera Nair", "meera@example.com", "9999100004", 1, "graduated"),
        ("Arjun Rao", "arjun@example.com", "", 2, "active"),
        ("Sunita Verma", "sunita@example.com", "9999100006", 4, "inactive"),
        ("Kiran Patil", "kiran@example.com", "9999100007", 3, "active"),
        ("Deepa Menon", "deepa@example.com", "", 4, "graduated"),
    ]
    cursor.executemany(
        "INSERT INTO students (name, email, phone, course_id, status) VALUES (?,?,?,?,?)",
        students,
    )

    conn.commit()
    conn.close()
    print("✅  Sample data seeded — 4 courses, 8 students")


# ════════════════════════════════════════════════════════════
# COURSE QUERIES
# .NET Equivalent: CourseRepository methods
# ════════════════════════════════════════════════════════════


def get_all_courses():
    """
    Fetch all courses with student counts.
    .NET Equivalent:
        context.Courses
               .Include(c => c.Students)
               .Select(c => new { c, StudentCount = c.Students.Count() })
               .ToList()
    """
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT c.*,
               COUNT(s.id) AS student_count
          FROM courses c
          LEFT JOIN students s ON s.course_id = c.id
         GROUP BY c.id
         ORDER BY c.name
    """
    ).fetchall()
    conn.close()
    return rows


def get_course(course_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM courses WHERE id = ?", (course_id,)).fetchone()
    conn.close()
    return row


def insert_course(name, code, description):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO courses (name, code, description) VALUES (?, ?, ?)",
            (name, code, description),
        )
        conn.commit()
        return True, "Course added successfully."
    except sqlite3.IntegrityError:
        return False, f"Course code '{code}' already exists."
    finally:
        conn.close()


# ════════════════════════════════════════════════════════════
# STUDENT QUERIES
# .NET Equivalent: StudentRepository methods
# ════════════════════════════════════════════════════════════


def get_all_students(search="", status_filter="", course_filter=""):
    """
    Fetch students with optional search + filter.
    .NET Equivalent:
        var q = context.Students.Include(s => s.Course).AsQueryable();
        if (!string.IsNullOrEmpty(search))
            q = q.Where(s => s.Name.Contains(search) || s.Email.Contains(search));
        if (!string.IsNullOrEmpty(status))
            q = q.Where(s => s.Status == status);
        return q.OrderByDescending(s => s.Enrolled).ToList();
    """
    conn = get_connection()
    query = """
        SELECT s.*, c.name AS course_name, c.code AS course_code
          FROM students s
          LEFT JOIN courses c ON c.id = s.course_id
         WHERE 1=1
    """
    params = []

    # Dynamic search — .NET: .Where(s => s.Name.Contains(search))
    if search:
        query += " AND (s.name LIKE ? OR s.email LIKE ? OR c.name LIKE ?)"
        like = f"%{search}%"
        params.extend([like, like, like])

    if status_filter:
        query += " AND s.status = ?"
        params.append(status_filter)

    if course_filter:
        query += " AND s.course_id = ?"
        params.append(course_filter)

    query += " ORDER BY s.enrolled DESC"

    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows


def get_student(student_id):
    """
    Fetch single student with course info.
    .NET Equivalent: context.Students.Include(s => s.Course).FirstOrDefault(s => s.Id == id)
    """
    conn = get_connection()
    row = conn.execute(
        """
        SELECT s.*, c.name AS course_name, c.code AS course_code,
               c.description AS course_description
          FROM students s
          LEFT JOIN courses c ON c.id = s.course_id
         WHERE s.id = ?
    """,
        (student_id,),
    ).fetchone()
    conn.close()
    return row


def insert_student(name, email, phone, course_id, status):
    """
    Insert a new student record.
    .NET Equivalent: context.Students.Add(student); context.SaveChanges();
    """
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO students (name, email, phone, course_id, status) VALUES (?,?,?,?,?)",
            (name, email, phone or None, course_id or None, status),
        )
        conn.commit()
        return True, "Student added successfully."
    except sqlite3.IntegrityError:
        return False, f"Email '{email}' is already registered."
    finally:
        conn.close()


def update_student(student_id, name, email, phone, course_id, status):
    """
    Update an existing student.
    .NET Equivalent:
        var s = await context.FindAsync(id);
        s.Name = name; ...
        context.SaveChanges();
    """
    conn = get_connection()
    try:
        conn.execute(
            """
            UPDATE students
               SET name       = ?,
                   email      = ?,
                   phone      = ?,
                   course_id  = ?,
                   status     = ?,
                   updated_at = datetime('now')
             WHERE id = ?
        """,
            (name, email, phone or None, course_id or None, status, student_id),
        )
        conn.commit()
        return True, "Student updated successfully."
    except sqlite3.IntegrityError:
        return False, f"Email '{email}' is already used by another student."
    finally:
        conn.close()


def delete_student(student_id):
    """
    Delete a student by ID.
    .NET Equivalent: context.Students.Remove(student); context.SaveChanges();
    """
    conn = get_connection()
    conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()


def get_stats():
    """
    Summary statistics for dashboard.
    .NET Equivalent: GroupBy + Count queries in LINQ
    """
    conn = get_connection()
    total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    active = conn.execute(
        "SELECT COUNT(*) FROM students WHERE status='active'"
    ).fetchone()[0]
    graduated = conn.execute(
        "SELECT COUNT(*) FROM students WHERE status='graduated'"
    ).fetchone()[0]
    n_courses = conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
    conn.close()
    return {
        "total": total,
        "active": active,
        "graduated": graduated,
        "courses": n_courses,
    }
