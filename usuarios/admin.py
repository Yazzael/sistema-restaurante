from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ['username', 'email', 'rol', 'activo', 'is_staff']
    list_filter = ['rol', 'activo', 'is_staff']
    search_fields = ['username', 'email']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Información del Restaurante', {
            'fields': ('rol', 'activo')
        }),
    )