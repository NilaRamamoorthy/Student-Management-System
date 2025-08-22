from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('student/<int:pk>/', views.student_detail, name='student_detail'),
    path('add/', views.add_student, name='add_student'),
    path('student/<int:student_id>/enroll/', views.add_enrollment, name='add_enrollment'),
]
