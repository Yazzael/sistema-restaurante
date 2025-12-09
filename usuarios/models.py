from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    """Usuario personalizado para el restaurante"""
    
    ROLES = (
        ('gerente', 'Gerente'),
        ('mesero', 'Mesero'),
        ('cocina', 'Cocina'),
        ('almacen', 'Almacén'),
        ('caja', 'Caja'),
    )
    
    rol = models.CharField(
        max_length=20,
        choices=ROLES,
        default='mesero',
        verbose_name='Rol'
    )
    
    activo = models.BooleanField(
        default=True,
        verbose_name='Activo'
    )
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
    
    def __str__(self):
        return f"{self.username} ({self.get_rol_display()})"