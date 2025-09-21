from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser



class Customer(AbstractUser):
    added_time = models.DateTimeField(auto_now_add=True)
    course = models.ManyToManyField('Course', through="CustomerCourse")

    def __str__(self):
        return f"{self.username}"





class Product(models.Model):
    owner = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    added_time = models.DateField(auto_now_add=True)
    brand = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"



class Course(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(verbose_name='Ta\'rifi')
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.name}"



class CustomerCourse(models.Model):
    customer_id = models.ForeignKey(Customer, on_delete=models.CASCADE)
    course_id = models.ForeignKey(Course, on_delete=models.CASCADE)

    class Meta:
       unique_together = [['customer_id', 'course_id']]