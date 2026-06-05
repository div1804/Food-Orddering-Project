from django.contrib import admin
from .models import Food,Order,OrderItem,Category
admin.site.register(Food)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Category)

