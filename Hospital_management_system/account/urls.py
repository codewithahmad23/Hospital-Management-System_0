from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views  import RegisterView,LoginView,LogoutView,ProfileViewSets,ChangePasswordView,home

router=DefaultRouter()
router.register(r'profile',ProfileViewSets,basename='profile')

urlpatterns = [
    path('', home),
    path('', include(router.urls)),
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',LoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password')
        
]
