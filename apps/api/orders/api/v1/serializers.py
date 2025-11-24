from rest_framework import serializers

from orders.models import Order, Discount, Tax


class OrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = "__all__"


class OrderBuyResponseSerializer(serializers.Serializer):
    session_url = serializers.CharField()


class DiscountSerializer(serializers.ModelSerializer):

    class Meta:
        model = Discount
        fields = "__all__"

class DiscountCheckSerializer(serializers.Serializer):
    code = serializers.CharField(required=True, help_text="Промокод")


class TaxSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tax
        fields = "__all__"
