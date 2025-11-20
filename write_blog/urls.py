from django.urls import path
from . import views

urlpatterns = [
    path('home1/', views.home1),
    path('home2/', views.home2),
    path('home3/', views.home3),
]