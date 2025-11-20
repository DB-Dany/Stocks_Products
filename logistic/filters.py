import django_filters
from .models import Stock


class StockFilter(django_filters.FilterSet):
    products = django_filters.NumberFilter(field_name='products__id')
    search = django_filters.CharFilter(method='filter_search')

    class Meta:
        model = Stock
        fields = ['products']

    def filter_search(self, queryset, name, value):
        """
        Поиск складов, где есть продукты с указанным названием или описанием
        """
        return queryset.filter(
            products__title__icontains=value
        ) | queryset.filter(
            products__description__icontains=value
        ).distinct()