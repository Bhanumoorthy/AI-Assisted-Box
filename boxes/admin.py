from django.contrib import admin
from .models import Order, OrderItem, Product, ShippingBox

admin.site.register(Product)
admin.site.register(ShippingBox)
admin.site.register(Order)
admin.site.register(OrderItem)
