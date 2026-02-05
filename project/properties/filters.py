import django_filters
from . import models

class PropertiesFilters(django_filters.FilterSet):

    class Meta:
        model = models.Properties
        fields = {
        'propert_type':['exact'],
        'price':['gte','lte'],
        'bedrooms':['exact'],
        'bathrooms':['exact'],
        'location':['icontains'],
        }
        property_type = django_filters.CharFilter()