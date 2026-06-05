from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-to-cart/<int:food_id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/',views.cart_view,name='cart'),
    path('remove-from-cart/<int:food_id>/',views.remove_from_cart,name='remove_from_cart'),
    path('increase/<int:food_id>/', views.increase_quantity, name='increase_quantity'),
    path('decrease/<int:food_id>/', views.decrease_quantity, name='decrease_quantity'),
    path('checkout/',views.checkout,name='checkout'),
    path('orders/',views.order_history,name='order_history'),
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
]