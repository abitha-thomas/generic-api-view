from django.urls import path

from .views import (
    EmployeeListCreateView,
    DepartmentListCreateView,
    EmployeeDeleteUpdateview,
    DepartmentDeleteUpdateview,
    
)

urlpatterns = [
  
    path('employee/', EmployeeListCreateView.as_view()),
    path('employee/<int:pk>/', EmployeeDeleteUpdateview.as_view()),
    
    path('department/', DepartmentListCreateView.as_view()),
    path('department/<int:pk>/', DepartmentDeleteUpdateview.as_view()),

]