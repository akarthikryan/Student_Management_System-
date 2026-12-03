from django.db.models import Count
from rest_framework import viewsets, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Student, Course, Enrollment, Teachers
from .serializers import StudentSerializer, CourseSerializer, EnrollmentSerializer, TeacherSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["first_name", "last_name", "email", "student_id", "department"]
    ordering_fields = ["created_at", "first_name", "student_id", "year"]

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.annotate(enrollment_count=Count("enrollments"))
    serializer_class = CourseSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "code", "instructor"]
    ordering_fields = ["name", "created_at"]

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.select_related("student", "course").all()
    serializer_class = EnrollmentSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ["student__first_name", "student__last_name", "student__student_id", "course__name"]
    
class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teachers.objects.all()
    serializer_class = TeacherSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["first_name", "last_name", "email"]
    ordering_fields = ["first_name", "last_name", "created_at"]

@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dashboard(request):
    students = Student.objects.all()
    return Response({
        "total_students": students.count(),
        "active_students": students.filter(status="active").count(),
        "inactive_students": students.filter(status="inactive").count(),
        "graduated_students": students.filter(status="graduated").count(),
        "total_courses": Course.objects.count(),
        "active_courses": Course.objects.filter(is_active=True).count(),
        "total_enrollments": Enrollment.objects.count(),
        "recent_students": StudentSerializer(students[:5], many=True, context={"request": request}).data,
        "department_stats": list(students.values("department").annotate(count=Count("id")).order_by("-count")[:6]),
    })
