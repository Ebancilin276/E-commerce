from django.contrib import admin
from .models import Product, Cart, CartItem, Order, OrderItem

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0

class CartAdmin(admin.ModelAdmin):
    inlines = [CartItemInline]

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemInline]
    list_display = ['id', 'user', 'total_price', 'status', 'created_at']

admin.site.register(Product)
admin.site.register(Cart, CartAdmin)
admin.site.register(Order, OrderAdmin)
