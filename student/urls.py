from django.urls import path

from .views import (
    StudentListCreateView,
    StudentDeleteUpdateView,
    DepartmentListCreateView,
    DepartmentDeleteUpdateView
)

urlpatterns = [
    path('student/', StudentListCreateView.as_view()),
    path('student/<int:pk>/', StudentDeleteUpdateView.as_view()),

    path('department/', DepartmentListCreateView.as_view()),
    path('department/<int:pk>/', DepartmentDeleteUpdateView.as_view()),
]