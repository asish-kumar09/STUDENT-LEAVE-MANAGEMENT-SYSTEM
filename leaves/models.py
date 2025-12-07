from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('teacher', 'Class Teacher'),
        ('hod', 'Head of Department'),
        ('admin', 'Admin'),
    )
    BRANCH_CHOICES = (
        ('CSE', 'Computer Science'),
        ('ECE', 'Electronics'),
        ('EEE', 'Electrical'),
        ('ME', 'Mechanical'),
    )

    SECTION_CHOICES = (
        ('A', 'Section A'),
        ('B', 'Section B'),
        ('C', 'Section C'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=70, choices=ROLE_CHOICES, default='student')
    branch = models.CharField(max_length=50, choices=BRANCH_CHOICES, null=True, blank=True)
    section = models.CharField(max_length=10, choices=SECTION_CHOICES, null=True, blank=True)
    assigned_teacher = models.ForeignKey(
        User, related_name="students", null=True, blank=True, on_delete=models.SET_NULL
    )


    def __str__(self):
        return f"{self.user.username} - {self.role}"

class LeaveRequest(models.Model):
    STATUS_CHOICES = (
        ('Pending Teacher', 'Pending Teacher'),
        ('Pending HOD', 'Pending HOD'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    )
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leaves')
    from_date = models.DateField()
    to_date = models.DateField()
    reason = models.TextField()
    status = models.CharField(max_length=20, default='Pending Teacher')
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='teacher_approvals')
    hod = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='hod_approvals')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.status}"


# Create your models here.
