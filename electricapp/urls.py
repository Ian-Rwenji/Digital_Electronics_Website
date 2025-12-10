from django.urls import path

from . import views


urlpatterns = [
    path('', views.home,name='home'),
    path('contact/', views.contact,name='contact'),
    path('bestseller/', views.bestseller,name='bestseller'),
    path('cart/', views.cart,name='cart'),
    path('shoes/', views.shoes,name='shoes'),
    path('shop/', views.shop,name='shop'),
    path('single/', views.single,name='single'),
    path('checkout/', views.checkout,name='checkout')



]
