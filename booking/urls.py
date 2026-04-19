from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('rooms/', views.room_list, name='room_list'),
    path('room/<int:pk>/', views.room_detail, name='room_detail'),
    path('booking/add/', views.add_booking, name='add_booking'), # ОСЫ ЖОЛДЫ ТЕКСЕР
]