from django.contrib import admin

from orders.models import Order, Discount, Tax

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    model = Order
    ordering = ["createdAt"]


@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    model = Discount
    ordering = ["createdAt"]
    list_display = ["name", "stripe_coupon_id"]
    

@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):
    model = Tax
    ordering = ["createdAt"]
    list_display = ["name", "stripe_tax_rate_id"]


