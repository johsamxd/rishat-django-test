from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.response import Response
from django.shortcuts import render
from django.urls import reverse

from payments.factory import get_payment_provider
from items.models import Item
from items.api.v1.serializers import ItemSerializer
from items.filters import ItemFilter


class ItemViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    filterset_class= ItemFilter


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
    

