from django.contrib import admin

from items.models import Item

@admin.register(Item)
class RateAdmin(admin.ModelAdmin):
    model = Item
    ordering = ["createdAt"]
    list_display = [
        "id",
        "name",
        "description",
        "price",
        "currency",
        "createdAt",
    ]
