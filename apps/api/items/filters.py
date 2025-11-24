from django_filters import rest_framework as filters
from django.db.models.functions import Cast
from django.db.models import CharField

from items.models import Item


class ItemFilter(filters.FilterSet):
    ordering = filters.OrderingFilter(
        fields=("created_at")
    )

    class Meta:
        model = Item
        fields = {
            "currency": ["exact"],
        }
