from django.contrib import admin
from .models import Department, Course, Student


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "head_of_dept"]
    search_fields = ["name", "code"]


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "department", "duration_years", "max_seats", "is_active"]
    list_filter = ["department", "is_active"]
    search_fields = ["name", "code"]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["roll_number", "name", "email", "course", "year_of_study", "gpa", "status", "city"]
    list_filter = ["status", "course__department", "year_of_study"]
    search_fields = ["name", "email", "roll_number"]
