import django_filters

from .models import NetworkNode


class NetworkNodeFilter(django_filters.FilterSet):
    """Фильтр для узлов сети по определенной стране"""

    country = django_filters.CharFilter(
        field_name="contacts__country",
        lookup_expr="iexact",
    )

    class Meta:
        model = NetworkNode
        fields = ["country"]
