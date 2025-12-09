from django.contrib import admin
from .models import Mesa, Comanda, DetalleComanda

@admin.register(Mesa)
class MesaAdmin(admin.ModelAdmin):
    list_display = ['numero', 'capacidad', 'estado']
    list_filter = ['estado']
    list_editable = ['estado']

class DetalleComandaInline(admin.TabularInline):
    model = DetalleComanda
    extra = 1

@admin.register(Comanda)
class ComandaAdmin(admin.ModelAdmin):
    list_display = ['id', 'mesa', 'mesero', 'estado', 'total', 'fecha_hora']
    list_filter = ['estado', 'fecha_hora']
    inlines = [DetalleComandaInline]