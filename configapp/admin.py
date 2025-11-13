from django.contrib import admin
from .models import Product, Category, Cart

admin.site.register([Product, Category, Cart])
