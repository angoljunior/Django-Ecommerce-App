from django.contrib import admin
from .models import ShippingAddress ,Order ,OrderItem
# Register your models here.

admin.site.register(ShippingAddress)
admin.site.register(Order)
admin.site.register(OrderItem)

#Create an OrderItemInline
class OrdertItemIline(admin.StackedInline):
    model = OrderItem
    extra = 0

class OrderAdmin(admin.ModelAdmin ):
    model= Order
    fields = ["user", "full_name","email" ,"shipping_address","shipped", "date_shipped"]
    inlines = [OrdertItemIline]

#Unrregisted Our Order Model
admin.site.unregister(Order)

#Register Our Order
admin.site.register(Order ,OrderAdmin)