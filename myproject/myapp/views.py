from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import SignupForm, StudentForm
from .models import Student

# Create your views here.

 
def home(request):
    students = Student.objects.order_by("-created_at")
    return render(request, "home.html", {"students": students})


def register_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save() # save in database
            return redirect("home")
    else:
        form = StudentForm()

    return render(request, "register.html", {"form": form})


def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save() # database save
            login(request, user)
            return redirect("home")
    else:
        form = SignupForm()

    return render(request, "registration/signup.html", {"form": form})
