from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE, related_name='profile')
    image = models.ImageField(default='default.jpg',upload_to='profile_pics')
    gender = models.CharField(default=[('Male','Male')], max_length=100, choices=[('Male', 'Male'),('Female', 'Female'),('Other', 'Other')])

    def __str__(self):
        return f'{self.user.username} Profile'
    
    @receiver(post_save, sender=User)
    def create_or_update_user_profile(sender, instance, created, **kwargs):
        if created:
            UserProfile.objects.create(user=instance)
        else:
            instance.profile.save()


class Feedbacks(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    feedback = models.CharField(max_length=1000)
    created_at = models.DateTimeField(default=timezone.now)
    def __str__(self):
        return f'{self.user.username} - {self.created_at.ctime()}'
    

