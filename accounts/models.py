from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # add fields related to student
    progress_data = models.TextField(blank=True)  # example progress data

class InstructorProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # add fields related to instructor
    bio = models.TextField(blank=True)

ROLE_CHOICES = (
    ('student', 'Student'),
    ('instructor', 'Instructor'),
)

class UserRole(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        # create role entry and profile according to role
        try:
            role = instance.userrole.role
        except UserRole.DoesNotExist:
            role = None
        if role == 'student':
            StudentProfile.objects.create(user=instance)
        elif role == 'instructor':
            InstructorProfile.objects.create(user=instance)

@receiver(pre_delete, sender=StudentProfile)
def delete_student_progress(sender, instance, **kwargs):
    # Clear progress data or related models here before deleting StudentProfile
    instance.progress_data = ""
    instance.save()
