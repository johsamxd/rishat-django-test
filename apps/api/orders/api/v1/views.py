from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from payments.factory import get_payment_provider
from orders.models import Order
from orders.api.v1.serializers import OrderSerializer


class OrderViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.UpdateModelMixin,
    mixins.CreateModelMixin,
):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

    @action(detail=True, methods=["get"])
    def buy(self, request, pk=None):
        order = self.get_object()
        provider = get_payment_provider()

        #TODO add link
        session_id = provider.create_checkout_session(
            order=order,
            success_url="http://127.0.0.1/success",
            cancel_url="http://127.0.0.1/cancel",
        )

        return Response({"session_id": session_id})
    


