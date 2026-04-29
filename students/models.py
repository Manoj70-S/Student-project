from django.db import models
from django.utils import timezone


# ─────────────────────────────────────────────────────────────────────────────
# Department  (top of the hierarchy — like a Category table in .NET)
# ─────────────────────────────────────────────────────────────────────────────
class Department(models.Model):
    """
    Academic department that owns one or more courses.
    Equivalent to a parent/lookup table in EF Core.
    """
    name = models.CharField(max_length=100, unique=True)          # e.g. "Computer Science"
    code = models.CharField(max_length=10, unique=True)            # e.g. "CS"
    description = models.TextField(blank=True)
    head_of_dept = models.CharField(max_length=100, blank=True)    # e.g. "Dr. Patel"
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Departments"

    def __str__(self):
        return f"{self.code} — {self.name}"


# ─────────────────────────────────────────────────────────────────────────────
# Course  (child of Department, parent of Student)
# ─────────────────────────────────────────────────────────────────────────────
class Course(models.Model):
    """
    A course offered by a department.
    ForeignKey to Department → demonstrates one-to-many (1:N) relationship.
    In EF Core this would be a navigation property with .Include().
    """
    DURATION_CHOICES = [
        (1, "1 Year"),
        (2, "2 Years"),
        (3, "3 Years"),
        (4, "4 Years"),
    ]

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,         # DELETE dept → delete all courses (like EF Cascade)
        related_name="courses",           # dept.courses.all()  ← reverse navigation
    )
    name = models.CharField(max_length=150)                        # e.g. "B.Tech Computer Science"
    code = models.CharField(max_length=20, unique=True)            # e.g. "BTCS"
    duration_years = models.PositiveSmallIntegerField(
        choices=DURATION_CHOICES, default=4
    )
    max_seats = models.PositiveIntegerField(default=60)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["department", "name"]

    def __str__(self):
        return f"{self.code} — {self.name}"

    @property
    def enrolled_count(self):
        """How many active students are enrolled right now."""
        return self.students.filter(status="active").count()


# ─────────────────────────────────────────────────────────────────────────────
# Student  (the main entity — leaf of the hierarchy)
# ─────────────────────────────────────────────────────────────────────────────
class Student(models.Model):
    """
    Core student record.
    ForeignKey to Course → demonstrates how Django ORM traverses relationships
    with __ (double-underscore) syntax, e.g.:
        Student.objects.filter(course__department__code="CS")
    Compare with EF Core:
        context.Students.Include(s => s.Course).ThenInclude(c => c.Department)
    """
    STATUS_CHOICES = [
        ("active", "Active"),
        ("inactive", "Inactive"),
        ("graduated", "Graduated"),
        ("suspended", "Suspended"),
    ]

    GENDER_CHOICES = [
        ("M", "Male"),
        ("F", "Female"),
        ("O", "Other"),
    ]

    # ── Personal info ─────────────────────────────────────────────────────────
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    photo = models.ImageField(
        upload_to="student_photos/", null=True, blank=True
    )                                                               # requires Pillow

    # ── Academic info ─────────────────────────────────────────────────────────
    roll_number = models.CharField(max_length=20, unique=True)     # e.g. "CS2024001"
    course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,        # DELETE course → keep student, set course to NULL
        null=True,
        blank=True,
        related_name="students",          # course.students.all()
    )
    year_of_study = models.PositiveSmallIntegerField(default=1)    # 1 / 2 / 3 / 4
    gpa = models.DecimalField(
        max_digits=4, decimal_places=2, null=True, blank=True      # e.g. 8.75
    )

    # ── Status & dates ────────────────────────────────────────────────────────
    status = models.CharField(
        max_length=10, choices=STATUS_CHOICES, default="active"
    )
    enrolled = models.DateField(default=timezone.now)              # used in order_by("-enrolled")
    updated_at = models.DateTimeField(auto_now=True)               # auto-updates on every save

    # ── Address ───────────────────────────────────────────────────────────────
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Students"

    def __str__(self):
        return f"{self.roll_number} — {self.name}"

    @property
    def age(self):
        """Calculated age from date_of_birth (not stored in DB)."""
        if self.date_of_birth:
            today = timezone.now().date()
            b = self.date_of_birth
            return today.year - b.year - ((today.month, today.day) < (b.month, b.day))
        return None

    @property
    def course_name(self):
        """Safe accessor — returns '—' if no course assigned."""
        return self.course.name if self.course else "—"
