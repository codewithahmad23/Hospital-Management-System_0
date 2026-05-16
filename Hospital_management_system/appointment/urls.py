from django.urls import path,include
from .views import DoctorScheduleViewSet,DoctorProfileViewSet,AppointmentViewSet
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register(r'doctor-profile',DoctorProfileViewSet,basename='doctor-profile')
router.register(r'doctor-schedule',DoctorScheduleViewSet,basename='doctor-schedule')
router.register(r'appointment',AppointmentViewSet,basename='appointment')

urlpatterns = [
    path('',include(router.urls))
]
