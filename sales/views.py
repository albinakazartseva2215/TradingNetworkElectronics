from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets

from sales.filters import NetworkNodeFilter
from sales.models import Contact, NetworkNode, Product
from sales.serializers import ContactSerializer, NetworkNodeSerializer, ProductSerializer
from users.permissions import IsActiveEmployee, IsActiveEmployeeOrReadOnly


class NetworkNodeViewSet(viewsets.ModelViewSet):
    """
    ViewSet для CRUD операций со звеньями сети (поставщиками).
    Запрещено обновление поля 'debt' через API.
    """

    queryset = NetworkNode.objects.all().select_related("supplier").prefetch_related("products")
    filter_backends = [DjangoFilterBackend]
    filterset_class = NetworkNodeFilter
    permission_classes = [IsActiveEmployee]
    serializer_class = NetworkNodeSerializer

    def get_queryset(self):
        """Оптимизация запроса"""
        queryset = super().get_queryset()

        # Дополнительная фильтрация, если нужно
        country = self.request.query_params.get("country", None)
        if country:
            queryset = queryset.filter(country__icontains=country)

        return queryset


class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet для продуктов"""

    queryset = Product.objects.all().select_related("network_node")
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            self.permission_classes = [IsActiveEmployee]
        else:
            self.permission_classes = [IsActiveEmployeeOrReadOnly]
        return [permission() for permission in self.permission_classes]


class ContactViewSet(viewsets.ModelViewSet):
    """ViewSet для продуктов"""

    queryset = Contact.objects.all().select_related("network_node")
    serializer_class = ContactSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            self.permission_classes = [IsActiveEmployee]
        else:
            self.permission_classes = [IsActiveEmployeeOrReadOnly]
        return [permission() for permission in self.permission_classes]
