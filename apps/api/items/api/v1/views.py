from rest_framework import mixins, status
from rest_framework.viewsets import GenericViewSet
from rest_framework.decorators import action
from rest_framework.response import Response

from items.models import Item
from items.api.v1.serializers import ItemSerializer

class ItemViewSet(
    GenericViewSet,
    mixins.RetrieveModelMixin
):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer

    def retrieve(self, request, *args, **kwargs):
        item = self.get_object()
        return render(
            request,
            "item.html",
            {
                "item": item,
                "public_key": "-",
            }
        )

    @action(methods=["get"], detail=True)
    def buy(self, request):
        return Response("Buy succeeded", status=status.HTTP_200_OK)