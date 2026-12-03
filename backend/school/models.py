from django.db import models

class Student(models.Model):
    STATUS_CHOICES = [("active", "Active"), ("inactive", "Inactive"), ("graduated", "Graduated")]
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    student_id = models.CharField(max_length=30, unique=True)
    department = models.CharField(max_length=100, blank=True)
    year = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="active")
    photo = models.ImageField(upload_to="students/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    instructor = models.CharField(max_length=120, blank=True)
    credits = models.PositiveSmallIntegerField(default=3)
    capacity = models.PositiveIntegerField(default=60)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.code} - {self.name}"

class Enrollment(models.Model):
    STATUS_CHOICES = [("enrolled", "Enrolled"), ("completed", "Completed"), ("dropped", "Dropped")]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    enrolled_on = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="enrolled")

    class Meta:
        unique_together = ("student", "course")
        ordering = ["-enrolled_on"]

    def __str__(self):
        return f"{self.student} / {self.course}"
    
    
class Teachers(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    hire_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["last_name", "first_name"]
        verbose_name = "Teacher"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"
