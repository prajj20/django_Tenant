from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="tenant_home"),
    path("projects/", views.project_list, name="tenant_projects"),
    
]

