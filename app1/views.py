from django.shortcuts import render,redirect
from app1.models import hod_model,faculty_model
from app1.forms import hod_form,faculty_form
from app1.forms1 import hod_u_form,faculty_u_form

def home_page(request):
    return render(request,"frontend_app1/home.html")

def hod_details(request):
    data=hod_model.objects.all()
    total_hod = hod_model.objects.count()  
    content={
        "data":data,
        "total_hod":total_hod
    }
    return render(request,"frontend_app1/hod_table.html",content)

def hod_empty_details(request):
    form=hod_form()
    if request.method=="POST":
        form=hod_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('hod101')
            
    else:
        form=hod_form()
        content={
           "form":form
        }   
    return render(request,"frontend_app1/hod_form.html",content)

def hod_update_details(request,id):
    data=hod_model.objects.get(id=id)
    if request.method=="POST":
        form=hod_u_form(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('hod101')
    else:
        form=hod_u_form(instance=data)
        content={
            "form":form
        }
        return render(request,"frontend_app1/hod_u_form.html",content)

def hod_delete_details(request,id):
    data=hod_model.objects.get(id=id)
    data.delete()
    return redirect('hod101')



def faculty_details(request):
    data=faculty_model.objects.all()
    total_faculty = faculty_model.objects.count()
    content={
        "data":data,
        "total_faculty":total_faculty
    }
    return render(request,"frontend_app1/faculty_table.html",content)

def faculty_empty_details(request):
    form=faculty_form()
    if request.method=="POST":
        form=faculty_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('faculty101')
            
    else:
        form=faculty_form()
        content={
           "form":form
        }   
    return render(request,"frontend_app1/faculty_form.html",content)

def faculty_update_details(request,id):
    data=faculty_model.objects.get(id=id)
    if request.method=="POST":
        form=faculty_u_form(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('faculty101')
    else:
        form=faculty_u_form(instance=data)
        content={
            "form":form
        }
        return render(request,"frontend_app1/faculty_u_form.html",content)

def faculty_delete_details(request,id):
    data=faculty_model.objects.get(id=id)
    data.delete()
    return redirect('faculty101')

