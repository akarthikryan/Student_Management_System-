from rest_framework import serializers
from .models import Student, Course, Enrollment, Teachers

class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    class Meta:
        model = Student
        fields = "__all__"
        read_only_fields = ("created_at",)
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip()

class CourseSerializer(serializers.ModelSerializer):
    enrollment_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Course
        fields = "__all__"
        read_only_fields = ("created_at",)

class EnrollmentSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.__str__", read_only=True)
    course_name = serializers.CharField(source="course.name", read_only=True)
    student_code = serializers.CharField(source="student.student_id", read_only=True)
    course_code = serializers.CharField(source="course.code", read_only=True)
    class Meta:
        model = Enrollment
        fields = "__all__"
        read_only_fields = ("enrolled_on",)
        
        
class TeacherSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    class Meta:
        model = Teachers
        fields = "__all__"
        read_only_fields = ("created_at",)
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip()
