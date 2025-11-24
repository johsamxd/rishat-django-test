from django.urls import path, include
from drf_spectacular.views import SpectacularJSONAPIView, SpectacularSwaggerView

from src.settings import BUILD
from src.api_urls import items_urls


class ItemsSpectacularAPIView(SpectacularJSONAPIView):
    urlconf = items_urls
    custom_settings = {
        "TITLE": "Items API",
        "SCHEMA_PATH_PREFIX": r"/api/v[0-9]",
    }

class ItemsSpectacularSwaggerView(SpectacularSwaggerView):
    match BUILD:
        case "LOCAL":
            url = '/schema/items/'
        case "DEV":
            url = '/schema/items/'

urlpatterns = [
    path("api/v1/items/", include("items.api.v1.urls")),
    path("schema/items/", ItemsSpectacularAPIView.as_view(), name="schema-items"),
    path("docs/items/", ItemsSpectacularSwaggerView.as_view(), name="swagger-ui-items"),
]