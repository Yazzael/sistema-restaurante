from django.db import models
from django.conf import settings
from comandas.models import Comanda

class Pago(models.Model):
    """Pagos realizados por los clientes"""
    METODO_CHOICES = (
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
    )
    
    comanda = models.ForeignKey(
        Comanda,
        on_delete=models.CASCADE,
        related_name='pagos',
        verbose_name='Comanda'
    )
    metodo = models.CharField(
        max_length=20,
        choices=METODO_CHOICES,
        verbose_name='Método de pago'
    )
    monto = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Monto'
    )
    propina = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Propina'
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Total'
    )
    fecha_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha y hora'
    )
    cajero = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Cajero'
    )
    
    class Meta:
        verbose_name = 'Pago'
        verbose_name_plural = 'Pagos'
        ordering = ['-fecha_hora']
    
    def __str__(self):
        return f"Pago #{self.id} - undefined"
    
    def save(self, *args, **kwargs):
        self.total = self.monto + self.propina
        super().save(*args, **kwargs)