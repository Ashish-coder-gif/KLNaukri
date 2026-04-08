from django.shortcuts import render, redirect
from .models import *


def employerapphomepage(request):
    return render(request, 'employerapp/employerhomepage.html')

def crudfunction(request):
    employees=Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html',{'employees':employees})
def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST['empid']
        empname = request.POST['empname']
        emploc = request.POST['emploc']
        empemail = request.POST['empemail']
        empphone = request.POST['empphone']

        add = Employerdetails(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empemail=empemail,
            empphone=empphone
        )
        add.save()

        return redirect('crudfunction')  # also fixed redirect

    return render(request, 'employerapp/crud.html')

def read_employee(request):
    employees=Employerdetails.objects.all()
    selected_emp=None
    if request.method == 'POST':
        read_empid=request.POST['read_empid']
        selected_emp=Employerdetails.objects.filter(empid=read_empid).first()
    context={
        'employees': employees,
        'selected_emp': selected_emp
    }
    return render(request,'employerapp/crud.html', context)

def update_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None
    message = None
    if request.method == 'POST':
        empid = request.POST['empid']
        selected_emp = Employerdetails.objects.filter(empid=empid).first()
        if "fetch" in request.POST:
            pass
        elif "update" in request.POST and selected_emp:
            selected_emp.empname = request.POST.get["empname"]
            selected_emp.emploc = request.POST.get["emploc"]
            selected_emp.empphone = request.POST.get["empphone"]
            selected_emp.empemail = request.POST.get["empemail"]
            selected_emp.save()
            message = "Employee updated successfully"
        return render(request,"employerapp/crud.html", {
            'employees': employees,
            "update_emp": selected_emp,
            "update_msg": message
        })

def delete_employee(request):
    employees = Employerdetails.objects.all()
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    context = {
        "employees": employees,
        "delete_msg": message,
        "selected_emp": None,
        "update_emp": None,
    }
    return render(request, "employerapp/crud.html", context)