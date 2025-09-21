from django.contrib import admin

# Register your models here.
from .models import Product, Customer, Course, CustomerCourse



admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Course)
admin.site.register(CustomerCourse)