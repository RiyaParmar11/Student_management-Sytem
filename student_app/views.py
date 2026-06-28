from django.shortcuts import render, redirect
from . models import Student, Payment, Attendance
from django.contrib.auth.models  import User
from django.contrib.auth import authenticate , login as auth_login , logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum


# Create your views here.
@login_required(login_url='login/')
def index(request):
    return render(request, 'index.html')

def showlist(request):
    student = Student.objects.all()
    search = request.GET.get('search')

    if search:
        student = student.filter(name__icontains=search)

    for s in student:
        paid = Payment.objects.filter(name=s).aggregate(
        total=Sum('payment_amount')
        )['total']

        if paid is None:
            paid = 0.0
        else:
            paid = float(paid)

        s.paid = paid
        s.remain = s.fees - paid

    return render(request, 'showlist.html', {'student':student})

def addstudent(request):
    if request.method == "POST":
        name = request.POST.get('name')
        gender = request.POST.get('gender')
        phone = request.POST.get('phone')
        city = request.POST.get('city')
        course = request.POST.get('course')
        fees = request.POST.get('fees')
        image = request.FILES.get('image')

        student = Student(name=name,gender=gender, phone=phone, city=city, course=course, fees=fees, image=image )
        student.save()

        return redirect(showlist)

    return render(request, 'addstudent.html')

def student_delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return redirect(showlist)


def student_update(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.gender = request.POST.get('gender')
        student.phone = request.POST.get('phone')
        student.city = request.POST.get('city')
        student.course = request.POST.get('course')
        student.fees = request.POST.get('fees')
        
        if request.FILES.get('image'):
            student.image = request.FILES.get('image')

        student.save()
        return redirect(showlist)

    return render(request, 'student_upadate.html', {'student':student})

def student_show(request, id):
    student = Student.objects.get(id=id)
    student.save()

    return render(request, 'student_show.html', {'student':student})



def showpayment(request):
    payment = Payment.objects.all()
    search = request.GET.get('search')

    if search:
        payment = payment.filter(name__name__icontains=search)

    return render(request, 'showpayment.html', {'payment': payment})

def addpayment(request):
    student = Student.objects.all()

    if request.method == "POST":
        student = request.POST.get('student')
        payment_method = request.POST.get('payment_method')
        payment_amount = request.POST.get('payment_amount')
        taken_by = request.POST.get('taken_by')
        paid_date = request.POST.get('paid_date')

        student = Student.objects.get(id=student)

        payment = Payment.objects.create(name=student, payment_amount=payment_amount, payment_method=payment_method, taken_by=taken_by, paid_date=paid_date)
        payment.save()

        return redirect(showpayment)
        
    return render(request, 'addpayment.html', {'student':student})

def payment_delete(request, id):
    payment = Payment.objects.get(id=id)
    payment.delete()

    return redirect(showpayment)

def payment_update(request, id):
    payment = Payment.objects.get
    return render(request)

def showattendance(request):
    return render(request, 'showattendance.html')

def about(request):
    return render(request,'about.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect(index)
        
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
        
    return render(request, 'login.html')

def logout(request):
    logout(request)
    return redirect(index)

def register(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request,'register.html',{'error':'username already exits'})
        
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect(login)

    return render(request,'register.html')

def showattendance(request):
    attendance = Attendance.objects.all()
    return render(request,'showattendance.html', {'attendance':attendance})


def markattendance(request):
    # markattendance = Attendance.objects.
    return render(request,'markattendance.html')

