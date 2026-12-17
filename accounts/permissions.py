from rest_framework.permissions import BasePermission, SAFE_METHODS

def _role(request):
    user = request.user
    if not (user and user.is_authenticated):
        return None
    return "admin" if user.is_superuser else user.role

class isAdmin(BasePermission):
    def has_permission(self, request, view):
        return _role(request) == "admin"

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        role = _role(request)
        if role is None:
            return False
        return request.method in SAFE_METHODS or role == "admin" 

class IsGudang(BasePermission):
    def has_permission(self, request, view):
        return _role(request) in ("admin", "gudang")

class IsSales(BasePermission):
    def has_permission(self, request, view):
        return _role(request) in ("admin", "sales")
