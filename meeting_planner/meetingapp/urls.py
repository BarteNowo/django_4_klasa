from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('detail/<int:id>', views.detail, name="detail"),
    path('rooms', views.rooms_list, name='rooms'),
]