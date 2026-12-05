from django.shortcuts import render
from rest_framework.generics import (
    ListCreateAPIView ,
    RetrieveUpdateDestroyAPIView)
from . models import Department ,Employee
from . serializers import EmployeeSerializer , DepartmentSerializer
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAdminUser

class EmployeeListCreateView(ListCreateAPIView ):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class EmployeeDeleteUpdateview(RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAdminUser]


class DepartmentListCreateView(ListCreateAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

class DepartmentDeleteUpdateview(RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer


