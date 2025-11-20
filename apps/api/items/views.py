from rest_framework.viewsets import GenericViewSet
from rest_framework.response import Response
from django.shortcuts import render

from items.models import Item
from items.payments.factory import get_payment_provider
from src.settings import STRIPE_PUBLIC_KEY


class ItemViewSet(GenericViewSet):
    queryset = Item.objects.all()

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()
        return render(
            request,
            "items/item.html",
            {
                "item": item,
                "public_key": STRIPE_PUBLIC_KEY,
            }
        )
    

class BuyItemView(GenericViewSet):
    queryset = Item.objects.all()

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()

        provider = get_payment_provider()
        session_id = provider.create_checkout_session(item)

        return Response({"session_id": session_id})