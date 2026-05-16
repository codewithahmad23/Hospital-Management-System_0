from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser)
    
class IsDoctor(BasePermission):
    def has_permission(self, request, view):
       return request.user.is_authenticated and  hasattr(request.user,'doctorprofile')
   
class IsPatient(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and  hasattr(request.user,'patientinfo')
    
class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj,'user'):
            return obj.user==request.user
        if hasattr(obj,'patient'):
            return obj.patient.user==request.user
        if hasattr(obj,'doctor'):
            return obj.doctor.user==request.user
        return False