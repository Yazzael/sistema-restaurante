from django.db import models
from django.conf import settings
from menu.models import Platillo

class Mesa(models.Model):
    """Mesas del restaurante"""
    ESTADO_CHOICES = (
        ('libre', 'Libre'),
        ('ocupada', 'Ocupada'),
        ('reservada', 'Reservada'),
    )
    
    numero = models.IntegerField(unique=True, verbose_name='Número')
    capacidad = models.IntegerField(default=4, verbose_name='Capacidad')
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default='libre',
        verbose_name='Estado'
    )
    
    class Meta:
        verbose_name = 'Mesa'
        verbose_name_plural = 'Mesas'
        ordering = ['numero']
    
    def __str__(self):
        return f"Mesa {self.numero} - {self.get_estado_display()}"


class Comanda(models.Model):
    """Órdenes del restaurante"""
    ESTADO_CHOICES = (
        ('pendiente', 'Pendiente'),
        ('en_cocina', 'En Cocina'),
        ('lista', 'Lista'),
        ('entregada', 'Entregada'),
        ('cancelada', 'Cancelada'),
    )
    
    mesa = models.ForeignKey(
        Mesa,
        on_delete=models.CASCADE,
        related_name='comandas',
        verbose_name='Mesa'
    )
    mesero = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comandas',
        verbose_name='Mesero'
    )
    fecha_hora = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha y hora'
    )
    estado = models.CharField(
        max_length=20,
        choices=ESTADO_CHOICES,
        default='pendiente',
        verbose_name='Estado'
    )
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        verbose_name='Total'
    )
    notas = models.TextField(
        blank=True,
        verbose_name='Notas especiales'
    )
    
    class Meta:
        verbose_name = 'Comanda'
        verbose_name_plural = 'Comandas'
        ordering = ['-fecha_hora']
    
    def __str__(self):
        return f"Comanda #{self.id} - Mesa {self.mesa.numero}"


class DetalleComanda(models.Model):
    """Platillos de cada comanda"""
    comanda = models.ForeignKey(
        Comanda,
        on_delete=models.CASCADE,
        related_name='detalles',
        verbose_name='Comanda'
    )
    platillo = models.ForeignKey(
        Platillo,
        on_delete=models.CASCADE,
        verbose_name='Platillo'
    )
    cantidad = models.IntegerField(default=1, verbose_name='Cantidad')
    precio_unitario = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Precio unitario'
    )
    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Subtotal'
    )
    notas = models.TextField(
        blank=True,
        verbose_name='Notas del platillo'
    )
    
    class Meta:
        verbose_name = 'Detalle de comanda'
        verbose_name_plural = 'Detalles de comandas'
    
    def __str__(self):
        return f"{self.cantidad}x {self.platillo.nombre}"
    
    def save(self, *args, **kwargs):
        self.subtotal = self.cantidad * self.precio_unitario
        super().save(*args, **kwargs)