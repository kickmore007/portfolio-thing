from django.contrib import admin
from .models import Category, Product

admin.site.register(Category)

class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock', 'created_at']
    list_editable = ['stock']  # Add this line
    fields = ['category', 'name', 'slug', 'description', 'price', 'stock', 'image']

admin.site.register(Product, ProductAdmin)  # Move this line here and link it to ProductAdmin
