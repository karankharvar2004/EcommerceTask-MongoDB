from django.urls import path
from .views import *

urlpatterns = [
    path('products/', ProductList.as_view()),
    path('products/<str:pk>/', ProductDetail.as_view()),
    path('cart/add/', AddToCart.as_view()),
    path('cart/remove/', RemoveFromCart.as_view()),
    path('cart/<str:pk>/', CartDetail.as_view()),
    path('checkout/', Checkout.as_view()),
]