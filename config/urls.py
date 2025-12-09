from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from usuarios.views import (

    login_view, 
    logout_view,
    mesero_dashboard,
    mesero_menu,
    mesero_crear_comanda,
    cocina_dashboard,
    cocina_cambiar_estado,
    caja_dashboard,
    caja_procesar_pago,
    ticket_descarga,
    almacen_dashboard,
    almacen_registrar_movimiento,
    almacen_historial,
    gerente_dashboard,
    gerente_cancelar_comanda,
    gerente_gestionar_usuarios,
    gerente_toggle_usuario,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    # Mesero
    path('mesero/', mesero_dashboard, name='mesero_dashboard'),
    path('mesero/menu/', mesero_menu, name='mesero_menu'),
    path('mesero/crear-comanda/', mesero_crear_comanda, name='mesero_crear_comanda'),
    
    # Cocina
    path('cocina/', cocina_dashboard, name='cocina_dashboard'),
    path('cocina/cambiar-estado/<int:comanda_id>/<str:nuevo_estado>/', cocina_cambiar_estado, name='cocina_cambiar_estado'),
    
    # Caja
    path('caja/', caja_dashboard, name='caja_dashboard'),
    path('caja/procesar-pago/<int:comanda_id>/', caja_procesar_pago, name='caja_procesar_pago'),
    path('caja/ticket/<int:pago_id>/', ticket_descarga, name='ticket_descarga'),
    
    # Almacén
    path('almacen/', almacen_dashboard, name='almacen_dashboard'),
    path('almacen/registrar-movimiento/', almacen_registrar_movimiento, name='almacen_registrar_movimiento'),
    path('almacen/historial/', almacen_historial, name='almacen_historial'),
    
    # Gerente
    path('gerente/', gerente_dashboard, name='gerente_dashboard'),
    path('gerente/cancelar-comanda/<int:comanda_id>/', gerente_cancelar_comanda, name='gerente_cancelar_comanda'),
    path('gerente/gestionar-usuarios/', gerente_gestionar_usuarios, name='gerente_gestionar_usuarios'),
    path('gerente/toggle-usuario/<int:usuario_id>/', gerente_toggle_usuario, name='gerente_toggle_usuario'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)