from rest_framework import mixins
from rest_framework.viewsets import GenericViewSet
from django.urls import reverse

from orders.models import Order
from payments.factory import get_payment_provider


class OrderViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    ):
    queryset = Order.objects.all()

    def retrieve(self, request, *args, **kwargs):
        order = self.get_object()

        success_url = request.build_absolute_uri(reverse("payment-success"))
        cancel_url = request.build_absolute_uri(reverse("payment-cancel"))

        provider = get_payment_provider()
        session_id = provider.create_checkout_session(
            order=order,
            success_url=success_url,
            cancel_url=cancel_url,
        )

        return Response({"session_id": session_id})
