from django.db import models

# Create your models here.
class Student(models.Model):
    gender = (
        ('male','male'),
        ('female','female')
    )
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=100, choices=gender)
    phone = models.IntegerField()
    city = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    fees = models.FloatField()
    image = models.ImageField(upload_to='media')

    def __str__(self):
        return self.name
    
class Payment(models.Model):
    payment_method = (
        ('Cash', 'Cash'),
        ('UPI', 'UPI'),
        ('Card', 'Card'),
    )
    name = models.ForeignKey(Student, on_delete=models.CASCADE)
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=20,choices=payment_method)
    taken_by = models.CharField(max_length=100)
    paid_date = models.DateField()

    def __str__(self):
        return self.name.name
    
class Attendance(models.Model):
    name = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.CharField(max_length=100)
    date = models.DateField()
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    