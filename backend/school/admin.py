from django.contrib import admin
from .models import Student, Course, Enrollment, Teachers
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Teachers)  # Register the Teachers model in the admin interface
