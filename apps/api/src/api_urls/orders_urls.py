from django.urls import path, include
from drf_spectacular.views import SpectacularJSONAPIView, SpectacularSwaggerView

from src.settings import BUILD
from src.api_urls import orders_urls


class OrdersSpectacularAPIView(SpectacularJSONAPIView):
    urlconf = orders_urls
    custom_settings = {
        "TITLE": "Orders API",
        "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",
    }

class OrdersSpectacularSwaggerView(SpectacularSwaggerView):
    match BUILD:
        case "LOCAL":
            url = '/schema/orders/'
        case "DEV":
            url = '/schema/orders/'

urlpatterns = [
    path("api/v1/orders/", include("orders.api.v1.urls")),
    path("schema/orders/", OrdersSpectacularAPIView.as_view(), name="schema-orders"),
    path("docs/orders/", OrdersSpectacularSwaggerView.as_view(), name="swagger-ui-orders"),
]