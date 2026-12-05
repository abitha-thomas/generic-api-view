from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=5, decimal_places=2)
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE ,
        related_name='employee'
    )
    def __str__(self):
            return self.name


    