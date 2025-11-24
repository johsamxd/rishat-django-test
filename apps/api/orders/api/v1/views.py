from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema

from payments.factory import get_payment_provider
from orders.models import Order, Discount, Tax
from orders.api.v1.serializers import OrderSerializer, OrderBuyResponseSerializer, DiscountSerializer, TaxSerializer
from src.settings import PAYMENT_SUCCESS_URL, PAYMENT_CANCEL_URL

class OrderViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @extend_schema(
        responses=OrderBuyResponseSerializer
    )
    @action(detail=True, methods=["get"])
    def buy(self, request, pk=None):
        order = self.get_object()
        provider = get_payment_provider()

        session_url = provider.create_checkout_session(
            order=order,
            success_url=PAYMENT_SUCCESS_URL,
            cancel_url=PAYMENT_CANCEL_URL,
        )

        return Response({"session_url": session_url})
    

class DiscountViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer


class TaxViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
):
    queryset = Tax.objects.all()
    serializer_class = TaxSerializer


