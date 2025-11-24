from django.contrib import admin

from orders.models import Order, Discount, Tax

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    model = Order
    ordering = ["createdAt"]
    readonly_fields = [f.name for f in Order._meta.fields]
    
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    model = Discount
    ordering = ["createdAt"]
    list_display = ("name", "percent_off", "stripe_coupon_id", "createdAt")
    readonly_fields = ("stripe_coupon_id",)
    

@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):
    model = Tax
    ordering = ["createdAt"]
    list_display = ("name", "percentage", "stripe_tax_rate_id", "createdAt")
    readonly_fields = ("stripe_tax_rate_id",)


