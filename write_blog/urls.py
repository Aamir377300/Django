from django.urls import path
from . import views

urlpatterns = [
    path("home/<str:homePage>/", views.home),
]