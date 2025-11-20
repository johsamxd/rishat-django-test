from django.urls import path, include
from rest_framework import routers

from apps.api.items.views import ItemViewSet, BuyItemView

router = routers.DefaultRouter()
router.register(r'item', ItemViewSet, "item")
router.register(r'buy', BuyItemView, "buy-item")

urlpatterns = [
    path('', include(router.urls)),
]
