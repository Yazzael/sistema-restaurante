from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.utils import timezone
from .models import Usuario

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if user.rol == 'gerente':
                return redirect('gerente_dashboard')
            elif user.rol == 'mesero':
                return redirect('mesero_dashboard')
            elif user.rol == 'cocina':
                return redirect('cocina_dashboard')
            elif user.rol == 'almacen':
                return redirect('almacen_dashboard')
            elif user.rol == 'caja':
                return redirect('caja_dashboard')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    
    return render(request, 'usuarios/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

from django.contrib.auth.decorators import login_required
from comandas.models import Mesa, Comanda

@login_required
def mesero_dashboard(request):
    if request.user.rol != 'mesero':
        return redirect('login')
    
    mesas = Mesa.objects.all()
    comandas = Comanda.objects.filter(mesero=request.user, estado__in=['pendiente', 'en_cocina', 'lista'])
    
    context = {
        'mesas': mesas,
        'comandas': comandas,
    }
    return render(request, 'usuarios/mesero_dashboard.html', context)

@login_required
def cocina_dashboard(request):
    if request.user.rol != 'cocina':
        return redirect('login')
    
    comandas_pendientes = Comanda.objects.filter(estado='pendiente').order_by('fecha_hora')
    
    comandas_en_prep = Comanda.objects.filter(estado='en_cocina').order_by('fecha_hora')
    
    context = {
        'comandas_pendientes': comandas_pendientes,
        'comandas_en_prep': comandas_en_prep,
    }
    return render(request, 'usuarios/cocina_dashboard.html', context)

@login_required
def caja_dashboard(request):
    if request.user.rol != 'caja':
        return redirect('login')
    
    comandas_listas = Comanda.objects.filter(estado='lista').order_by('-fecha_hora')
    
    context = {
        'comandas': comandas_listas,
    }
    return render(request, 'usuarios/caja_dashboard.html', context)

from almacen.models import Insumo

@login_required
def almacen_dashboard(request):
    if request.user.rol != 'almacen':
        return redirect('login')
    
    insumos = Insumo.objects.all()
    insumos_bajos = [i for i in insumos if i.necesita_reabastecimiento]
    
    context = {
        'insumos': insumos,
        'insumos_bajos': insumos_bajos,
    }
    return render(request, 'usuarios/almacen_dashboard.html', context)

from django.shortcuts import get_object_or_404
from menu.models import Platillo, Categoria
from comandas.models import DetalleComanda
from django.db.models import Sum

@login_required
def mesero_menu(request):
    """Ver el menú para crear comandas"""
    if request.user.rol != 'mesero':
        return redirect('login')
    
    categorias = Categoria.objects.filter(activo=True).prefetch_related('platillos')
    mesas_libres = Mesa.objects.filter(estado='libre')
    
    context = {
        'categorias': categorias,
        'mesas_libres': mesas_libres,
    }
    return render(request, 'usuarios/mesero_menu.html', context)


@login_required
def mesero_crear_comanda(request):
    """Crear una nueva comanda"""
    if request.user.rol != 'mesero':
        return redirect('login')
    
    if request.method == 'POST':
        mesa_id = request.POST.get('mesa_id')
        platillos_ids = request.POST.getlist('platillos')
        cantidades = request.POST.getlist('cantidades')
        notas_comanda = request.POST.get('notas_comanda', '')
        
        mesa = get_object_or_404(Mesa, id=mesa_id)
        
        comanda = Comanda.objects.create(
            mesa=mesa,
            mesero=request.user,
            estado='pendiente',
            notas=notas_comanda
        )
        
        total = 0
        for i, platillo_id in enumerate(platillos_ids):
            if platillo_id:
                platillo = Platillo.objects.get(id=platillo_id)
                cantidad = int(cantidades[i])
                
                DetalleComanda.objects.create(
                    comanda=comanda,
                    platillo=platillo,
                    cantidad=cantidad,
                    precio_unitario=platillo.precio,
                    subtotal=platillo.precio * cantidad
                )
                total += platillo.precio * cantidad
        
        comanda.total = total
        comanda.estado = 'en_cocina'
        comanda.save()
        
        mesa.estado = 'ocupada'
        mesa.save()
        
        messages.success(request, f'Comanda #{comanda.id} creada exitosamente')
        return redirect('mesero_dashboard')
    
    return redirect('mesero_menu')

@login_required
def cocina_cambiar_estado(request, comanda_id, nuevo_estado):
    """Cambiar el estado de una comanda"""
    if request.user.rol != 'cocina':
        return redirect('login')
    
    comanda = get_object_or_404(Comanda, id=comanda_id)
    
    if nuevo_estado in ['en_cocina', 'lista']:
        comanda.estado = nuevo_estado
        comanda.save()
        
        estado_texto = 'EN PREPARACIÓN' if nuevo_estado == 'en_cocina' else 'LISTA'
        messages.success(request, f'Comanda #{comanda.id} marcada como {estado_texto}')
    
    return redirect('cocina_dashboard')

from caja.models import Pago
from decimal import Decimal

@login_required
def caja_procesar_pago(request, comanda_id):
    """Procesar el pago de una comanda"""
    if request.user.rol != 'caja':
        return redirect('login')
    
    comanda = get_object_or_404(Comanda, id=comanda_id)
    
    if request.method == 'POST':
        metodo = request.POST.get('metodo')
        propina = Decimal(request.POST.get('propina', 0))
        
        if propina < 0:
            propina = 0
        
        pago = Pago.objects.create(
            comanda=comanda,
            metodo=metodo,
            monto=comanda.total,
            propina=propina,
            cajero=request.user
        )
        
        comanda.estado = 'entregada'
        comanda.save()
        
        comanda.mesa.estado = 'libre'
        comanda.mesa.save()
        
        messages.success(request, f'Pago procesado. Total: ${comanda.total + propina}')
        
        return redirect('ticket_descarga', pago_id=pago.id)
    
    context = {'comanda': comanda}
    return render(request, 'usuarios/caja_procesar_pago.html', context)

from almacen.models import MovimientoInsumo

@login_required
def almacen_registrar_movimiento(request):
    """Registrar entrada o salida de insumos"""
    if request.user.rol != 'almacen':
        return redirect('login')
    
    if request.method == 'POST':
        insumo_id = request.POST.get('insumo_id')
        tipo = request.POST.get('tipo')
        cantidad = Decimal(request.POST.get('cantidad'))
        notas = request.POST.get('notas', '')
        
        insumo = get_object_or_404(Insumo, id=insumo_id)
        
        MovimientoInsumo.objects.create(
            insumo=insumo,
            tipo=tipo,
            cantidad=cantidad,
            usuario=request.user,
            notas=notas
        )
        
        if tipo == 'entrada':
            insumo.cantidad += cantidad
            messages.success(request, f'Entrada registrada: +{cantidad} {insumo.unidad} de {insumo.nombre}')
        else:
            insumo.cantidad -= cantidad
            messages.success(request, f'Salida registrada: -{cantidad} {insumo.unidad} de {insumo.nombre}')
        
        insumo.save()
        
        return redirect('almacen_dashboard')
    
    insumos = Insumo.objects.all()
    context = {'insumos': insumos}
    return render(request, 'usuarios/almacen_registrar_movimiento.html', context)

@login_required
def almacen_historial(request):
    """Ver historial de movimientos"""
    if request.user.rol != 'almacen':
        return redirect('login')
    
    movimientos = MovimientoInsumo.objects.all().order_by('-fecha_hora')[:50]
    
    context = {'movimientos': movimientos}
    return render(request, 'usuarios/almacen_historial.html', context)

@login_required
def gerente_dashboard(request):
    """Dashboard principal del gerente"""
    if request.user.rol != 'gerente':
        return redirect('admin:index')
    
    total_comandas_hoy = Comanda.objects.filter(
        fecha_hora__date=timezone.now().date()
    ).count()
    
    total_ventas_hoy = Comanda.objects.filter(
        fecha_hora__date=timezone.now().date(),
        estado='entregada'
    ).aggregate(Sum('total'))['total__sum'] or 0
    
    comandas_activas = Comanda.objects.exclude(estado__in=['entregada', 'cancelada']).count()
    
    comandas_activas_list = Comanda.objects.exclude(
        estado__in=['entregada', 'cancelada']
    ).order_by('-fecha_hora')
    
    context = {
        'total_comandas_hoy': total_comandas_hoy,
        'total_ventas_hoy': total_ventas_hoy,
        'comandas_activas': comandas_activas,
        'comandas_activas_list': comandas_activas_list,
    }
    return render(request, 'usuarios/gerente_dashboard.html', context)

@login_required
def gerente_cancelar_comanda(request, comanda_id):
    """Solo el gerente puede cancelar comandas"""
    if request.user.rol != 'gerente':
        messages.error(request, 'Solo el gerente puede cancelar comandas')
        return redirect('login')
    
    comanda = get_object_or_404(Comanda, id=comanda_id)
    
    if request.method == 'POST':
        motivo = request.POST.get('motivo', '')
        
        comanda.estado = 'cancelada'
        comanda.notas += f"\n[CANCELADA por {request.user.username}] Motivo: {motivo}"
        comanda.save()
        
        comanda.mesa.estado = 'libre'
        comanda.mesa.save()
        
        messages.success(request, f'Comanda #{comanda.id} cancelada')
        return redirect('gerente_dashboard')
    
    context = {'comanda': comanda}
    return render(request, 'usuarios/gerente_cancelar_comanda.html', context)


@login_required
def gerente_gestionar_usuarios(request):
    """Gestionar empleados (alta/baja)"""
    if request.user.rol != 'gerente':
        return redirect('login')
    
    usuarios = Usuario.objects.filter(is_superuser=False).order_by('-activo', 'username')
    
    context = {'usuarios': usuarios}
    return render(request, 'usuarios/gerente_gestionar_usuarios.html', context)


@login_required
def gerente_toggle_usuario(request, usuario_id):
    """Activar/desactivar empleado"""
    if request.user.rol != 'gerente':
        return redirect('login')
    
    usuario = get_object_or_404(Usuario, id=usuario_id)
    
    if usuario.is_superuser:
        messages.error(request, 'No puedes desactivar a un superusuario')
        return redirect('gerente_gestionar_usuarios')
    
    usuario.activo = not usuario.activo
    usuario.is_active = usuario.activo
    usuario.save()
    
    estado = "activado" if usuario.activo else "desactivado"
    messages.success(request, f'Usuario {usuario.username} {estado}')
    
    return redirect('gerente_gestionar_usuarios')

@login_required
def ticket_descarga(request, pago_id):
    """Generar ticket de compra para descargar"""
    pago = get_object_or_404(Pago, id=pago_id)
    
    context = {
        'pago': pago,
        'comanda': pago.comanda,
    }
    return render(request, 'usuarios/ticket_descarga.html', context)

