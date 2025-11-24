from rest_framework import serializers
from items.models import Item


class ItemSerializer(serializers.ModelSerializer):
    price = serializers.SerializerMethodField()
    currency = serializers.SerializerMethodField()

    class Meta:
        model = Item
        fields = [
            "id",
            "name",
            "description",
            "price",
            "currency",
        ]

    def get_price(self, obj: Item):
        """Преобразуем центы → нормальную цену."""
        return round(obj.price / 100, 2)

    def get_currency(self, obj: Item):
        """Делаем валюту в верхнем регистре."""
        return obj.currency.upper()
