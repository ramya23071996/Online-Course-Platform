from django.db import models
from django.contrib.auth.models import User
from accounts.models import StudentProfile

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

class Enrollment(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    progress = models.FloatField(default=0)  # example progress percentage
