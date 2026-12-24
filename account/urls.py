from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
     path('signup', views.signup_view, name='signup'),
     path('', views.first, name='first'),
     path('login/', views.login_view, name='login'),
     path('logout/', views.logout_view, name='logout'),
     path('about/',views.about,name='about'),
     path('home/',views.home,name='home'),
     path('contact/',views.contact,name='contact'),
     path('subject/', views.subject ,name='subject'),
     path('subdata/', views.subdata ,name='subdata'),
     path('ch/', auth_views.PasswordChangeView.as_view(template_name='box/chenge_password.html', success_url='/login/' ), name='ch'),

    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart', views.view_cart, name='view_cart'),
    path('remove/<int:product_id>/',views.remove_from_cart, name='remove_from_cart'),
    path('increase/<int:product_id>/',views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:product_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('checkout/', views.checkout, name='checkout'),
    path( 'order-success/<int:order_id>/', views.order_success,name='order_success'),
    path('checkout/',
     views.checkout,
     name='checkout'),
]

