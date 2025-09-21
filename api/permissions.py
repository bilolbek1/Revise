from rest_framework.permissions import BasePermission



class CheckStartPermission(BasePermission):
    def has_permission(self, request, view):
        username = request.user.username
        return bool(username.startswith("b"))







# class CheckStartPermission(BasePermission):
#     def has_permission(self, request, view):
#         return super().has_permission(request, view)