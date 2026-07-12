"""
URL configuration for Privacy_Preserving_EMR_Search project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from users import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('send_otp/', views.send_otp),
    path('verify/', views.verify),

    path('admin_login_page/', views.admin_login_page, name='admin_login_page'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('add_user/', views.add_user),
    path('revoke/<int:id>/', views.revoke_user),
    path('activate/<int:id>/', views.activate_user),
    path('delete/<int:id>/', views.delete_user),

    path('patient_booking/', views.patient_booking),

    path('nurse_dashboard/', views.nurse_dashboard, name='nurse_dashboard'),
    path('assign_doctor/', views.assign_doctor),

    path('doctor_dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('save_emr/', views.save_emr),
    path('search/', views.search),
]