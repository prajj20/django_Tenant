from django.db import models
from tenants.models import Tenant

class Project(models.Model):
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.title} ({self.tenant.name})"
