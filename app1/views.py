from django.shortcuts import render,redirect
from app1.models import employee
from app1.forms import employee_form

# Create your views here.

def new_employee(request):
    data = employee.objects.all()
    form1 = employee_form()
    
    if request.method == 'POST':
        form1 = employee_form(request.POST)
        if form1.is_valid():
            form1.save()
            return redirect('Home_page')
        
    context={
        'data':data,
        'form1':form1
    }
    
    return render(request,'app1_Tem/home.html',context)
            
