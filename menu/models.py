from django.db import models

class Categoria(models.Model):
    """Categorías de platillos (Entradas, Platos fuertes, Postres, etc.)"""
    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    descripcion = models.TextField(blank=True, verbose_name='Descripción')
    activo = models.BooleanField(default=True, verbose_name='Activo')
    
    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
    
    def __str__(self):
        return self.nombre


class Platillo(models.Model):
    """Platillos del menú del restaurante"""
    nombre = models.CharField(max_length=200, verbose_name='Nombre')
    descripcion = models.TextField(verbose_name='Descripción')
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Precio'
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='platillos',
        verbose_name='Categoría'
    )
    imagen = models.ImageField(
        upload_to='platillos/',
        blank=True,
        null=True,
        verbose_name='Imagen'
    )
    disponible = models.BooleanField(
        default=True,
        verbose_name='Disponible'
    )
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Fecha de creación'
    )
    
    class Meta:
        verbose_name = 'Platillo'
        verbose_name_plural = 'Platillos'
        ordering = ['categoria', 'nombre']
    
    def __str__(self):
        return f"{self.nombre} - undefined"