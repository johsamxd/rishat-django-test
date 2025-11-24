from django.urls import path, include
from rest_framework import routers

from items.views import ItemViewSet, BuyItemView, payment_success, payment_cancel

router = routers.DefaultRouter()
router.register(r'item', ItemViewSet, "item")
router.register(r'buy', BuyItemView, "buy-item")

urlpatterns = [
    path('', include(router.urls)),
    path("payment/success/", payment_success, name="payment-success"),
    path("payment/cancel/", payment_cancel, name="payment-cancel"),
]
