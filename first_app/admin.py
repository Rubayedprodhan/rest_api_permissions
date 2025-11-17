from django.contrib import admin
from .models import Product, Review

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'price', 'in_stock']

@admin.register(Review)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['product', 'reviewer', 'rating', 'comment', 'created']
