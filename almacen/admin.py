from django.contrib import admin
from .models import Insumo, MovimientoInsumo

@admin.register(Insumo)
class InsumoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'cantidad', 'unidad', 'minimo_stock', 'necesita_reabastecimiento']
    list_filter = ['unidad']
    search_fields = ['nombre']

@admin.register(MovimientoInsumo)
class MovimientoInsumoAdmin(admin.ModelAdmin):
    list_display = ['insumo', 'tipo', 'cantidad', 'usuario', 'fecha_hora']
    list_filter = ['tipo', 'fecha_hora']
    readonly_fields = ['fecha_hora']