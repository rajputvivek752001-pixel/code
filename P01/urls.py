from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('courses/', views.CourseListCreateView.as_view(), name='courses'),
    path('enroll/', EnrollView.as_view(), name='enroll'),
    path('students/<int:id>/enrollments/', StudentEnrollmentsView.as_view(), name='student-enrollments'),
]
