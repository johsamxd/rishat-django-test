from django.urls import path, include
from rest_framework import routers

from items.api.v1.views import ItemViewSet

router = routers.DefaultRouter()
router.register(r'', ItemViewSet, "items")

urlpatterns = [
    path('', include(router.urls)),
]
