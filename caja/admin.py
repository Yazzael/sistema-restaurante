from django.contrib import admin
from .models import Pago

@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ['id', 'comanda', 'metodo', 'monto', 'propina', 'total', 'cajero', 'fecha_hora']
    list_filter = ['metodo', 'fecha_hora']
    readonly_fields = ['fecha_hora', 'total']
    search_fields = ['comanda__id', 'cajero__username']