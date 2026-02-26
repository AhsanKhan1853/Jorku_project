from django.urls import path,include
from . import views
from .views import LoginViewWithMessage



urlpatterns = [
    path('', views.home, name='home'),
    path('user-register/',views.user_register,name='user_register'),
    path('user-login/',LoginViewWithMessage.as_view(template_name='user-login.html'),name='user_login'),
    path('user-logout/',views.logout,name='user_logout'),
    path('profile/',views.profile,name='profile'),
    path('edit-profile/',views.edit_profile,name='edit_profile'),
    # path('feedbacks/',views.feedbacks,name='feedbacks'),
]
