import django_filters
from .models import Employee

class EmployeeFilter(django_filters.FilterSet):
    designation = django_filters.CharFilter(lookup_expr='iexact', field_name='designation')
    emp_name = django_filters.CharFilter(lookup_expr='icontains', field_name='emp_name')
    # emp_id = django_filters.RangeFilter(field_name='emp_id')
    id_min = django_filters.CharFilter(method='filter_by_id_range')
    id_max = django_filters.CharFilter(method='filter_by_id_range')
    class Meta:
        model = Employee
        fields = ['designation', 'emp_name',]

    def filter_by_id_range(self, queryset, name, value):
        if name == 'id_min':
            return queryset.filter(emp_id__gte=value)
        elif name == 'id_max':
            return queryset.filter(emp_id__lte=value)
        return queryset