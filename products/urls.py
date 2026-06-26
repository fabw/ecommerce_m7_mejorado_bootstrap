from django.urls import path
from . import views


urlpatterns = [
    path('', views.product_list, name='product_list'),

    path('create/', views.product_create, name='product_create'),
    path('edit/<int:id>/', views.product_edit, name='product_edit'),
    path('delete/<int:id>/', views.product_delete, name='product_delete'),

    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:id>/', views.cart_add, name='cart_add'),
    path('cart/update/<int:id>/', views.cart_update, name='cart_update'),
    path('cart/remove/<int:id>/', views.cart_remove, name='cart_remove'),

    path('checkout/', views.checkout_confirm, name='checkout_confirm'),
    path('order/success/<int:orden_id>/', views.order_success, name='order_success'),
]