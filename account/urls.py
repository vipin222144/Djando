from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.signup_view, name='signup'),
     path('login/', views.login_view, name='login'),
     path('dashboard/', views.dashboard, name='dashboard'),
     path('logout/', views.logout_view, name='logout'),
     path('dash/',views.dash,name='dash'),
     path('home/',views.home,name='home'),
     path('contact/',views.contact,name='contact'),
     path('subject/', views.subject ,name='subject'),
     path('subdata/', views.subdata ,name='subdata'),
     path('ch/', auth_views.PasswordChangeView.as_view(template_name='box/chenge_password.html', success_url='/login/' ), name='ch'),

    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart', views.view_cart, name='view_cart'),

]