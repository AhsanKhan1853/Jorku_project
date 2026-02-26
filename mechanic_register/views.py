from django.shortcuts import render,redirect
from .forms import MechanicRegisterForm
from django.contrib.auth.models import User
from .models import MechanicRegister
from django.contrib import messages
# Create your views here.

def serve_register(request):
    if request.method == 'POST':
        form = MechanicRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            print("Form is valid......")
            messages.success(request, f'Your account has been created! You are now able to log in.')
            print(form.errors)
            for field, errors in form.errors.items():
                print(f"Field {field} errors: {errors}")
            return redirect('/')
        else:
            print("Form is invalid......")
            print(form.errors)
            for field, errors in form.errors.items():
                print(f"Field {field} errors: {errors}")
    else:
        form = MechanicRegisterForm()
    return render(request, 'serve-register.html',{'form':form})