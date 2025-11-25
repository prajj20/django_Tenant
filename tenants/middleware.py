from .models import Tenant

class PathTenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
       
        path = request.path.strip("/").split("/")

       
        if len(path) >= 2 and path[0] == "tenant":
            tenant_slug = path[1]
            try:
                request.tenant = Tenant.objects.get(domain=tenant_slug)
            except Tenant.DoesNotExist:
                request.tenant = None
        else:
            request.tenant = None  # no tenant selected

        return self.get_response(request)
