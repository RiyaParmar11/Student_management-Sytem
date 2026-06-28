from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('showlist/', views.showlist, name='showlist'),
    path('addstudent/', views.addstudent),
    path('showpayment/', views.showpayment),
    path('addpayment/', views.addpayment),
    path('showattendance/', views.showattendance),
    path('about/', views.about),
    path('payment_delete/<int:id>', views.payment_delete),
    path('student_delete/<int:id>', views.student_delete),
    path('student_upadate/<int:id>', views.student_update),
    path('student_show/<int:id>', views.student_show),
    path('login/', views.login),
    path('logout/', views.logout, name='logout'),
    path('register/',views.register),
    path('showattendance/',views.showattendance),
    path('markattendance/', views.markattendance)
]