from django.contrib import admin
from . models import Student, Payment, Attendance

# Register your models here.
admin.site.register(Student)
admin.site.register(Payment)
admin.site.register(Attendance)