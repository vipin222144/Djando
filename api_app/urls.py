from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [
    path('',views.profile,name='profile'),
    path('create',views.create,name='create'),
    path('token',obtain_auth_token),
    path('a',TokenObtainPairView.as_view() ),
    path('ab',TokenRefreshView.as_view() ),
]
