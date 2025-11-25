
from django.contrib import admin
from django.urls import path , include
from core.views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path("tenant/<str:tenant_domain>/", include("core.urls")),
]
