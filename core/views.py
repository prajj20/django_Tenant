from django.http import HttpResponse
from .models import Project

def home(request, tenant_domain=None):
    if not request.tenant:
        return HttpResponse("Invalid tenant")
    return HttpResponse(f"Welcome {request.tenant.name}")

def project_list(request, tenant_domain=None):
    if not request.tenant:
        return HttpResponse("Invalid tenant")

    projects = Project.objects.filter(tenant=request.tenant)

    if not projects.exists():
        return HttpResponse("No projects for this tenant")

    html = f"<h2>Projects for {request.tenant.name}</h2><ul>"
    for p in projects:
        html += f"<li>{p.title}</li>"
    html += "</ul>"

    return HttpResponse(html)
