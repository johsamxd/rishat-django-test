from django.urls import path, include
from rest_framework import routers

from orders.api.v1.views import OrderViewSet, DiscountViewSet, TaxViewSet

router = routers.DefaultRouter()
router.register(r'discounts', DiscountViewSet, "orders-discounts")
router.register(r'taxes', TaxViewSet, "orders-taxes")
router.register(r'', OrderViewSet, "orders")

urlpatterns = [
    path('', include(router.urls)),
]
