from django import forms
from .models import Student, Course


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "name", "email", "phone", "gender", "date_of_birth",
            "roll_number", "course", "year_of_study", "gpa",
            "status", "enrolled", "address", "city", "state", "photo",
        ]
        widgets = {
            "name":          forms.TextInput(attrs={"class": "form-control"}),
            "email":         forms.EmailInput(attrs={"class": "form-control"}),
            "phone":         forms.TextInput(attrs={"class": "form-control"}),
            "gender":        forms.Select(attrs={"class": "form-select"}),
            "date_of_birth": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "roll_number":   forms.TextInput(attrs={"class": "form-control"}),
            "course":        forms.Select(attrs={"class": "form-select"}),
            "year_of_study": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 4}),
            "gpa":           forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "status":        forms.Select(attrs={"class": "form-select"}),
            "enrolled":      forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "address":       forms.Textarea(attrs={"class": "form-control", "rows": 2}),
            "city":          forms.TextInput(attrs={"class": "form-control"}),
            "state":         forms.TextInput(attrs={"class": "form-control"}),
            "photo":         forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
