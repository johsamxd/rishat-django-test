from rest_framework.viewsets import GenericViewSet
from rest_framework.response import Response
from django.shortcuts import render
from django.urls import reverse

from items.models import Item
from items.serializers import ItemSerializer
from payments.factory import get_payment_provider
from src.settings import STRIPE_KEYS


class ItemViewSet(GenericViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()
        serializer = ItemSerializer(item)
        public_key = STRIPE_KEYS[item.currency]["public"]

        return render(
            request,
            "items/item.html",
            {
                "item": serializer.data,
                "public_key": public_key,
            }
        )
    

class BuyItemView(GenericViewSet):
    queryset = Item.objects.all()

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()

        success_url = request.build_absolute_uri(reverse("payment-success"))
        cancel_url = request.build_absolute_uri(reverse("payment-cancel"))

        provider = get_payment_provider()
        session_id = provider.create_checkout_session(item=item,
            success_url=success_url,
            cancel_url=cancel_url,)

        return Response({"session_id": session_id})
    

def payment_success(request):
    return render(request, "payments/success.html")

def payment_cancel(request):
    return render(request, "payments/cancel.html")
    

