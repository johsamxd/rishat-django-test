from django.urls import path, include
from rest_framework import routers

from orders.api.v1.views import OrderViewSet

router = routers.DefaultRouter()
router.register(r'', OrderViewSet, "orders")

urlpatterns = [
    path('', include(router.urls)),
]
