"""
URL configuration for records_project project.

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
from app1.views import (home_page,hod_details,hod_empty_details,hod_update_details,hod_delete_details,
                        faculty_details,faculty_empty_details,faculty_update_details,faculty_delete_details)
urlpatterns = [
    path('admin/', admin.site.urls),
    
    path("",home_page,name='home101'),
    

    path("hod101/",hod_details,name='hod101'),
    path("hod102/",hod_empty_details,name='hod102'),
    path("hod_update101/<int:id>/",hod_update_details,name='hod_update101'),
    path("hod_delete101/<int:id>/",hod_delete_details,name='hod_delete101'),

    path("faculty101/",faculty_details,name='faculty101'),
    path("faculty102/",faculty_empty_details,name='faculty102'),
    path("faculty_update101/<int:id>/",faculty_update_details,name='faculty_update101'),
    path("faculty_delete101/<int:id>/",faculty_delete_details,name='faculty_delete101'),



]