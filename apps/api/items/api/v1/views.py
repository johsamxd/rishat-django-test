from rest_framework.viewsets import GenericViewSet
from rest_framework.response import Response
from django.shortcuts import render

from items.models import Item


class ItemViewSet(GenericViewSet):
    queryset = Item.objects.all()

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()
        return render(
            request,
            "items/item.html",
            {
                "item": item,
                "public_key": "-",
            }
        )
    

class BuyItemView(GenericViewSet):
    def retrieve(self, request, *args, **kwargs):
        # здесь будет Stripe-логика
        return Response({"session_id": "TEST"})