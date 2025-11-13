from .views import *
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    path('adminuser/', adminUserPage, name='adminUser'),
    path('user/', userPage, name='userPage'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutUser, name='logout'),
    path('products', adminproduct, name='product'),
    path('delete/<int:pk>/', delete_product, name='delete_product'),
    path('delete_category/<int:pk>/', delete_category, name='delete_category'),
    path('add_product/', addproduct, name='add_product'),
    path('update_update/<int:pk>/', update_product, name='update_update'),
    path('add_category/', addcategory, name='add_category'),
    # path('userlist/',admin_userlist, name='admin_userlist'),
    path('cart/', user_cart, name='cart'),
    path('add-to-cart/<int:pk>/', add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:cart_id>/', remove_from_cart, name='remove_from_cart'),
    path('cart/', user_cart, name='user-cart'),

    path('increase-quantity/<int:pk>/', increase_quantity, name='increase_quantity'),
    path('decrease-quantity/<int:pk>/', decrease_quantity, name='decrease_quantity'),
    path('remove-from-cart/<int:cart_id>/', remove_from_cart, name='remove_from_cart'),

]
