from django.db import models
from django.conf import settings

class Insumo(models.Model):
    """Insumos del restaurante"""
    UNIDAD_CHOICES = (
        ('kg', 'Kilogramos'),
        ('lt', 'Litros'),
        ('pz', 'Piezas'),
        ('pqt', 'Paquetes'),
    )
    
    nombre = models.CharField(max_length=200, verbose_name='Nombre')
    descripcion = models.TextField(blank=True, verbose_name='Descripción')
    cantidad = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Cantidad'
    )
    unidad = models.CharField(
        max_length=10,
        choices=UNIDAD_CHOICES,
        verbose_name='Unidad'
    )
    minimo_stock = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Stock mínimo'
    )
    
    class Meta:
        verbose_name = 'Insumo'
        verbose_name_plural = 'Insumos'
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} ({self.cantidad} {self.unidad})"
    
    @property
    def necesita_reabastecimiento(self):
        return self.cantidad <= self.minimo_stock


class MovimientoInsumo(models.Model):
    """Entradas y salidas de insumos"""
    TIPO_CHOICES = (
        ('entrada', 'Entrada'),
        ('salida', 'Salida'),
    )
    
    insumo = models.ForeignKey(
        Insumo,
        on_delete=models.CASCADE,
        related_name='movimientos',
        verbose_name='Insumo'
    )
    tipo = models.CharField(
        max_length=10,
        choices=TIPO_CHOICES,
        verbose_name='Tipo'
    )
    cantidad = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Cantidad'
    )
    fecha_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha y hora'
    )
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Usuario'
    )
    notas = models.TextField(blank=True, verbose_name='Notas')
    
    class Meta:
        verbose_name = 'Movimiento de insumo'
        verbose_name_plural = 'Movimientos de insumos'
        ordering = ['-fecha_hora']
    
    def __str__(self):
        return f"{self.get_tipo_display()} - {self.insumo.nombre}"