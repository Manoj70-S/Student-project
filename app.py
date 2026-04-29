"""
BACKEND / ENTRY POINT — app.py
.NET Equivalent: Program.cs + Controllers combined

Full Stack Demo: Flask + SQLite + Bootstrap 5
Run: python app.py
"""

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    jsonify,
    abort,
)
import database as db

# ── App setup ─────────────────────────────────────────────
# .NET Equivalent: var builder = WebApplication.CreateBuilder(args)
app = Flask(__name__)

# Secret key for session/flash messages
# .NET Equivalent: builder.Services.AddSession() + Data Protection key
app.secret_key = "dev-secret-key-change-in-production-xyz123"


# ════════════════════════════════════════════════════════════
# STUDENT ROUTES
# .NET Equivalent: [Route("students")] StudentController
# ════════════════════════════════════════════════════════════


@app.route("/")
def home():
    """Redirect root URL to student list"""
    return redirect(url_for("student_list"))


@app.route("/students/")
def student_list():
    """
    Show all students — supports search + filter via GET params.
    .NET Equivalent: [HttpGet] public IActionResult Index(string search, string status)
    """
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "")
    course_filter = request.args.get("course", "")

    students = db.get_all_students(search, status_filter, course_filter)
    courses = db.get_all_courses()
    stats = db.get_stats()

    return render_template(
        "index.html",
        students=students,
        courses=courses,
        stats=stats,
        search=search,
        status_filter=status_filter,
        course_filter=course_filter,
        result_count=len(students),
    )


@app.route("/students/<int:student_id>/")
def student_detail(student_id):
    """
    Show a single student's profile.
    .NET Equivalent: [HttpGet("{id}")] public IActionResult Details(int id)
    """
    student = db.get_student(student_id)
    if not student:
        abort(404)  # .NET Equivalent: return NotFound();
    return render_template("detail.html", student=student)


@app.route("/students/add/", methods=["GET", "POST"])
def add_student():
    """
    GET  → Show empty form
    POST → Validate and save new student
    .NET Equivalent:
        [HttpGet]  public IActionResult Create()
        [HttpPost] public IActionResult Create(StudentViewModel model)
    """
    courses = db.get_all_courses()
    errors = {}

    if request.method == "POST":
        # Extract form data — .NET: model binding from [FromForm]
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        course_id = request.form.get("course_id") or None
        status = request.form.get("status", "active")

        # ── Validation ──────────────────────────────────────
        # .NET Equivalent: ModelState.IsValid checks
        if not name or len(name) < 3:
            errors["name"] = "Name must be at least 3 characters."
        elif not all(c.isalpha() or c.isspace() for c in name):
            errors["name"] = "Name can only contain letters and spaces."

        if not email:
            errors["email"] = "Email is required."
        elif "@" not in email or "." not in email.split("@")[-1]:
            errors["email"] = "Enter a valid email address."

        if phone and not phone.isdigit():
            errors["phone"] = "Phone must contain digits only."
        elif phone and len(phone) not in [10, 11]:
            errors["phone"] = "Phone must be 10 or 11 digits."

        # ── Save if valid ────────────────────────────────────
        if not errors:
            ok, message = db.insert_student(name, email, phone, course_id, status)
            if ok:
                # Flash message — .NET Equivalent: TempData["Success"] = "..."
                flash(f"✅ Student '{name}' added successfully!", "success")
                return redirect(url_for("student_list"))
            else:
                errors["email"] = message

        # Re-render form with errors
        flash("❌ Please correct the errors below.", "danger")

    return render_template(
        "add.html",
        courses=courses,
        errors=errors,
        form=request.form,  # Repopulate fields on error
        action="Add",
        title="Add New Student",
    )


@app.route("/students/<int:student_id>/edit/", methods=["GET", "POST"])
def edit_student(student_id):
    """
    GET  → Show pre-filled form
    POST → Validate and update student
    .NET Equivalent:
        [HttpGet("{id}")]  public IActionResult Edit(int id)
        [HttpPost("{id}")] public IActionResult Edit(int id, StudentViewModel model)
    """
    student = db.get_student(student_id)
    if not student:
        abort(404)

    courses = db.get_all_courses()
    errors = {}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        course_id = request.form.get("course_id") or None
        status = request.form.get("status", "active")

        # Validation (same as add)
        if not name or len(name) < 3:
            errors["name"] = "Name must be at least 3 characters."
        if not email or "@" not in email:
            errors["email"] = "Enter a valid email address."
        if phone and not phone.isdigit():
            errors["phone"] = "Phone must contain digits only."

        if not errors:
            ok, message = db.update_student(
                student_id, name, email, phone, course_id, status
            )
            if ok:
                flash(f"✅ '{name}' updated successfully!", "success")
                return redirect(url_for("student_detail", student_id=student_id))
            else:
                errors["email"] = message

        flash("❌ Please correct the errors below.", "danger")

    return render_template(
        "add.html",
        student=student,
        courses=courses,
        errors=errors,
        form=request.form if request.method == "POST" else student,
        action="Edit",
        title=f"Edit — {student['name']}",
    )


@app.route("/students/<int:student_id>/delete/")
def delete_student(student_id):
    """
    Delete student and redirect to list.
    .NET Equivalent: [HttpPost("{id}")] public IActionResult Delete(int id)
    """
    student = db.get_student(student_id)
    if not student:
        abort(404)
    name = student["name"]
    db.delete_student(student_id)
    flash(f"🗑️ Student '{name}' has been deleted.", "warning")
    return redirect(url_for("student_list"))


# ════════════════════════════════════════════════════════════
# COURSE ROUTES
# ════════════════════════════════════════════════════════════


@app.route("/courses/")
def course_list():
    """Show all courses with student counts"""
    courses = db.get_all_courses()
    return render_template("courses.html", courses=courses)


@app.route("/courses/add/", methods=["GET", "POST"])
def add_course():
    """Add a new course"""
    errors = {}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        code = request.form.get("code", "").strip().upper()
        description = request.form.get("description", "").strip()

        if not name:
            errors["name"] = "Course name is required."
        if not code:
            errors["code"] = "Course code is required."

        if not errors:
            ok, message = db.insert_course(name, code, description)
            if ok:
                flash(f"✅ Course '{name}' ({code}) created!", "success")
                return redirect(url_for("course_list"))
            else:
                errors["code"] = message

    return render_template(
        "course_form.html",
        errors=errors,
        form=request.form,
        title="Add New Course",
    )


# ════════════════════════════════════════════════════════════
# JSON API ROUTE
# .NET Equivalent: [ApiController] returning Ok(data)
# ════════════════════════════════════════════════════════════


@app.route("/api/students/")
def api_students():
    """
    JSON API — returns student list as JSON.
    .NET Equivalent: return Ok(students);

    Test: http://127.0.0.1:5000/api/students/
    Search: http://127.0.0.1:5000/api/students/?search=ravi
    """
    search = request.args.get("search", "")
    rows = db.get_all_students(search=search)

    # Convert sqlite3.Row objects to plain dicts for JSON serialisation
    students = [dict(row) for row in rows]

    return jsonify(
        {
            "count": len(students),
            "search": search,
            "students": students,
        }
    )


@app.route("/api/stats/")
def api_stats():
    """Summary statistics as JSON"""
    return jsonify(db.get_stats())


# ════════════════════════════════════════════════════════════
# ERROR HANDLERS
# .NET Equivalent: UseExceptionHandler / UseStatusCodePages
# ════════════════════════════════════════════════════════════


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


# ════════════════════════════════════════════════════════════
# STARTUP
# .NET Equivalent: app.Run() in Program.cs
# ════════════════════════════════════════════════════════════

if __name__ == "__main__":
    # Initialise DB tables on first run
    # .NET Equivalent: dotnet ef database update
    db.init_db()
    db.seed_db()

    print("\n" + "=" * 55)
    print("  🎓  Student Directory — Flask Full Stack Demo")
    print("=" * 55)
    print("  App     →  http://127.0.0.1:5000")
    print("  API     →  http://127.0.0.1:5000/api/students/")
    print("  Stop    →  Ctrl + C")
    print("=" * 55 + "\n")

    # debug=True = hot reload on code changes (like dotnet watch run)
    app.run(debug=True, host="127.0.0.1", port=5000)
