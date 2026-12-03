from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import StudentViewSet, CourseViewSet, EnrollmentViewSet, TeacherViewSet, dashboard
router = DefaultRouter()
router.register("students", StudentViewSet)
router.register("courses", CourseViewSet)
router.register("enrollments", EnrollmentViewSet)
router.register("teachers", TeacherViewSet)  # Register the TeacherViewSet
urlpatterns = [
    path("dashboard/", dashboard), 
    path("", include(router.urls)),
]
