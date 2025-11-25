from django.contrib import admin
from .models import Project

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "tenant")
    list_filter = ("tenant",)
    search_fields = ("title",)
