import django_tables2 as tables
from .models import *

class PagoTabla(tables.Table):
    class Meta:
        model = Pago
        template_name = "django_tables2/bootstrap.html"
        fields = ("total","fecha_registro")