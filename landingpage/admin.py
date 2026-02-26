from django.contrib import admin
from .forms import UserProfile
from.models import Feedbacks
# Register your models here.

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user','gender')

@admin.register(Feedbacks)
class Feedbacks(admin.ModelAdmin):
    list_display = ('user', 'feedback','created_at')

