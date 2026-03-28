from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "age", "course", "phone", "message"]
        labels = {
            "name": "Full Name",
            "email": "Email Address",
            "age": "Age",
            "course": "Preferred Course",
            "phone": "Phone (Optional)",
            "message": "Goals (Optional)",
        }
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "input",
                    "placeholder": "e.g., Arjun Sharma",
                    "autocomplete": "name",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "input",
                    "placeholder": "e.g., arjun@email.com",
                    "autocomplete": "email",
                }
            ),
            "age": forms.NumberInput(
                attrs={
                    "class": "input",
                    "placeholder": "e.g., 18",
                    "inputmode": "numeric",
                }
            ),
            "course": forms.Select(attrs={"class": "input"}),
            "phone": forms.TextInput(
                attrs={
                    "class": "input",
                    "placeholder": "e.g., +91 98765 43210",
                    "autocomplete": "tel",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "input textarea",
                    "placeholder": "Tell us what you want to learn...",
                    "rows": 4,
                }
            ),
        }

    course = forms.ChoiceField(
        label="Preferred Course",
        choices=[
            ("", "Select a course"),
            ("web", "Web Development"),
            ("data", "Data Analytics"),
            ("uiux", "UI/UX Design"),
            ("ai", "AI Foundations"),
        ],
        widget=forms.Select(attrs={"class": "input"}),
    )


class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    username = forms.CharField(
        widget=forms.TextInput(attrs={"class": "input", "placeholder": "Username"})
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={"class": "input", "placeholder": "you@example.com"}
        ),
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "input", "placeholder": "Password"}
        )
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "input", "placeholder": "Confirm password"}
        )
    )
