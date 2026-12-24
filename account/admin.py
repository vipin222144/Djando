from django.contrib import admin
from .models import Subject, Order, OrderItem

admin.site.register(Subject)
admin.site.register(Order)
admin.site.register(OrderItem)