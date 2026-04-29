from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q

from .models import Student, Course
from .forms import StudentForm


def student_list(request):
    """
    List all students with optional search + status filter.
    Demonstrates: QuerySet filtering, Q objects, template context.
    EF Core equiv: context.Students.Where(...).ToList()
    """
    query  = request.GET.get("q", "").strip()
    status = request.GET.get("status", "")

    students = Student.objects.select_related("course__department").order_by("name")

    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(email__icontains=query) |
            Q(roll_number__icontains=query)
        )
    if status:
        students = students.filter(status=status)

    context = {
        "students":      students,
        "query":         query,
        "status_filter": status,
        "status_choices": Student.STATUS_CHOICES,
        "total":         Student.objects.count(),
        "active_count":  Student.objects.filter(status="active").count(),
    }
    return render(request, "students/index.html", context)


def student_detail(request, pk):
    """
    Student profile page.
    Demonstrates: get_object_or_404 (safe FK lookup like FindAsync + NotFound).
    """
    student = get_object_or_404(Student.objects.select_related("course__department"), pk=pk)
    return render(request, "students/detail.html", {"student": student})


def student_add(request):
    """
    Add a new student (GET = blank form, POST = save).
    Demonstrates: ModelForm, form validation, redirect-after-POST (PRG pattern).
    EF Core equiv: [HttpGet] Add() + [HttpPost] Add(StudentDto dto)
    """
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student '{student.name}' added successfully.")
            return redirect("student_list")
    else:
        form = StudentForm()

    return render(request, "students/student_form.html", {"form": form, "action": "Add"})


def student_edit(request, pk):
    """
    Edit an existing student.
    Demonstrates: pre-populated ModelForm with instance=student.
    EF Core equiv: [HttpGet] Edit(id) + [HttpPost] Edit(StudentDto dto)
    """
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"Student '{student.name}' updated successfully.")
            return redirect("student_detail", pk=student.pk)
    else:
        form = StudentForm(instance=student)

    return render(request, "students/student_form.html", {
        "form": form, "student": student, "action": "Edit"
    })


def student_delete(request, pk):
    """
    Confirm + delete a student (GET = confirm page, POST = delete).
    Demonstrates: safe two-step delete with confirmation.
    """
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        name = student.name
        student.delete()
        messages.success(request, f"Student '{name}' deleted.")
        return redirect("student_list")

    return render(request, "students/confirm_delete.html", {"student": student})
