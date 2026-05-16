from rest_framework.permissions import BasePermission
 
 
class IsDoctor(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role=='DOCTOR'
    
class IsPatient(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role=='PATIENT'
    
class  IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.role=='ADMIN'
    

     
class IsOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.is_staff:
            return True

        # highest confidence path first
        if hasattr(obj, 'labtest'):
            return obj.labtest.prescription.created_by == request.user

        if hasattr(obj, 'prescription'):
            return obj.prescription.created_by == request.user

        if hasattr(obj, 'created_by'):
            return obj.created_by == request.user

        return False