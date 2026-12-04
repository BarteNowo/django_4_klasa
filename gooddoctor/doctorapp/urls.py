from django.urls import path
from . import views

urlpatterns = [
    path('wizyta/', views.wizyta, name='wizyta'),
]