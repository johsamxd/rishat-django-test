from django.contrib import admin

from orders.models import Order, Discount, Tax

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    model = Order
    ordering = ["createdAt"]
    readonly_fields = []
    list_display = ["id"]

    def save_model(self, request, obj, form, change):
        # сначала сохраняем Order, чтобы появился obj.id
        super().save_model(request, obj, form, change)

    def save_related(self, request, form, formsets, change):
        # после того как существует obj.id — можно сохранять M2M
        super().save_related(request, form, formsets, change)



@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    model = Discount
    ordering = ["createdAt"]



@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):
    model = Tax
    ordering = ["createdAt"]


