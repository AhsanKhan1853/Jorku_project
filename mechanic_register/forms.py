from django.forms import models
from django.contrib.auth.models import User
from django import forms
from .models import MechanicRegister


class MechanicRegisterForm(forms.ModelForm):
    class Meta:
        model = MechanicRegister
        fields = ['username', 'first_name', 'last_name', 'phone_number', 'email', 'whatsapp_number', 'latitude','longitude','shop_address','shop_name', 'mechanic_type', 'work_time']

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Username is already taken.')
        return username
    
    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Email is already registered.')
        return email
    
    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        if len(phone_number) != 11:
            raise forms.ValidationError('Phone number should be 11 digits.')
        return phone_number
    
    def clean_whatsapp_number(self):
        whatsapp_number = self.cleaned_data['whatsapp_number']
        if len(whatsapp_number) != 11:
            raise forms.ValidationError('Whatsapp number should be 11 digits.')
        return whatsapp_number
    
    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 16:
            raise forms.ValidationError('Age should be 16 or above.')
        return age
    
    
    def clean_work_time(self):
        work_time = self.cleaned_data['work_time']
        if work_time > 24:
            raise forms.ValidationError('Work time should be 24 hours or less.')
        return work_time
    