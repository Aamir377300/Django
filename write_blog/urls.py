from django.urls import path
from . import views

urlpatterns = [
    # path("home1/", views.home),
    path("home1/", views.dynamic_templates),
]