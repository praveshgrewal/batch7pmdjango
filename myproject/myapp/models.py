from django.db import models


class Student(models.Model):
    COURSE_CHOICES = [
        ("web", "Web Development"),
        ("data", "Data Analytics"),
        ("uiux", "UI/UX Design"),
        ("ai", "AI Foundations"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    course = models.CharField(max_length=30, choices=COURSE_CHOICES)
    phone = models.CharField(max_length=15, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"
