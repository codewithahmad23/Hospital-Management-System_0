from rest_framework.permissions import BasePermission

class IsInvoiceAllowed(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['DOCTOR', 'PATIENT', 'RECEPTIONIST']
    