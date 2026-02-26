from django.urls import path
from . import views



urlpatterns = [
    path('', views.serve_register, name='serve_register'),
]
