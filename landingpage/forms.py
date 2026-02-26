from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile

class UserRegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100)
    phone_number = forms.CharField(max_length=20)
    whatsapp_number = forms.CharField(max_length=20)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['first_name','username', 'phone_number', 'whatsapp_number','email','password1','password2']


class ProfileUpdateForm(forms.ModelForm):

    class Meta:

        model = UserProfile
        fields = ['image', 'gender']