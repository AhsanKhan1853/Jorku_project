from django.shortcuts import render,redirect
from .forms import UserRegisterForm
from django.contrib import messages
from django.contrib.auth import views as auth_views
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from .models import Feedbacks
from django.contrib.auth.models import User
from .forms import ProfileUpdateForm
from django.http import JsonResponse
# Create your views here.

def home(request):
    if request.method == 'POST':
        content = request.POST.get('feedback')
        if request.user.is_authenticated:
            if content:
                feedback = Feedbacks(user=request.user, feedback=content)
                feedback.save()
                messages.success(request, 'Your feedback has been submitted!')
                return redirect('home')
        else:
            messages.error(request, 'You must be Logged in to submit feedback!')
            return redirect('home')

    return render(request, 'index.html')



def user_register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth.login(request,user)
            messages.success(request, f'Your account has been created!')
            return redirect('home')
        else:
            print("Form is invalid......")
            print(form.errors)
            for field, errors in form.errors.items():
                print(f"Field {field} errors: {errors}")
        return render(request, 'user-register.html', {'form': form})

    else:
        form = UserRegisterForm()
    return render(request, 'user-register.html', {'form': form})

class LoginViewWithMessage(auth_views.LoginView):
    template_name = 'user-login.html'

    success_message = "You are Sucessfully logged in"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'status': 'error',
                    'message': "You are already logged in! Log Out First"
                })
            messages.info(request, "You are already logged in! Log Out First")
            return redirect(request.META.get('HTTP_REFERER','/'))  # Redirect to your index page
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, self.success_message)
        return response
    
def logout(request):
    auth.logout(request)
    messages.info(request, "You have been logged out")
    return redirect('/')


@login_required
def profile(request):

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST,request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile')
    
    else:
        form = ProfileUpdateForm(instance=request.user)

    context = {
        'form': form
    }
    return render(request, 'user-profile.html', context)


@login_required
def edit_profile(request):

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST,request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile')
    
    else:
        form = ProfileUpdateForm(instance=request.user)

    context = {
        'form': form
    }
    return render(request, 'edit-profile.html', context)

# @login_required
# def feedbacks(request):
#     if request.method == 'POST':
#         content = request.POST.get('feedback')
#         if content:
#             feedback = Feedbacks(user=request.user, feedback=content)
#             feedback.save()
#             messages.success(request, 'Your feedback has been submitted!')
#             return redirect('home')
#     else:
#         # feedback = Feedbacks(user=request.user, feedback=feedback)
#         messages.error(request, 'Failed to submit feedback!')
#     return render(request, 'index.html')

