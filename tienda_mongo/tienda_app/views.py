from django.shortcuts import render, redirect
from django.http import Http404  # 👈 Necesario para lanzar el 404 manualmente
from django.contrib import messages
from django.db.models import Q, Sum
from bson import ObjectId  # 👈 Crucial para que MongoDB reconozca el ID en formato hexadecimal
from .models import Producto
from .forms import ProductoForm


# ── LISTAR ────────────────────────────────────────────────────────────────────
def producto_lista(request):
    """Vista principal: lista todos los productos con búsqueda y filtros."""
    busqueda  = request.GET.get('q', '')
    categoria = request.GET.get('categoria', '')

    productos = Producto.objects.all()

    if busqueda:
        productos = productos.filter(
            Q(nombre__icontains=busqueda) | Q(sku__icontains=busqueda)
        )
    if categoria:
        productos = productos.filter(categoria=categoria)

    # Estadísticas para el dashboard
    total_productos = Producto.objects.count()
    total_activos   = Producto.objects.filter(activo=True).count()
    stock_total     = Producto.objects.aggregate(t=Sum('stock'))['t'] or 0

    context = {
        'productos':      productos,
        'busqueda':       busqueda,
        'categoria_sel':  categoria,
        'categorias':     Producto.CATEGORIAS,
        'total_productos': total_productos,
        'total_activos':   total_activos,
        'stock_total':     stock_total,
    }
    return render(request, 'tienda_app/lista.html', context)


# ── DETALLE ───────────────────────────────────────────────────────────────────
def producto_detalle(request, pk):
    """Ver el detalle completo de un producto."""
    try:
        # Convertimos el string 'pk' en un ObjectId real de Mongo
        producto = Producto.objects.get(_id=ObjectId(pk))
    except (Producto.DoesNotExist, ValueError):
        raise Http404("No Producto matches the given query.")
        
    return render(request, 'tienda_app/detalle.html', {'producto': producto})


# ── CREAR ─────────────────────────────────────────────────────────────────────
def producto_crear(request):
    """Formulario para crear un nuevo producto."""
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" creado correctamente.')
            return redirect('lista')
        else:
            messages.error(request, '❌ Revisa los campos del formulario.')
    else:
        form = ProductoForm()

    return render(request, 'tienda_app/form.html', {
        'form':   form,
        'titulo': 'Agregar Producto',
        'boton':  'Guardar producto',
        'accion': 'crear',
    })


# ── EDITAR ────────────────────────────────────────────────────────────────────
def producto_editar(request, pk):
    """Formulario para editar un producto existente."""
    try:
        # Convertimos el string 'pk' en un ObjectId real de Mongo
        producto = Producto.objects.get(_id=ObjectId(pk))
    except (Producto.DoesNotExist, ValueError):
        raise Http404("No Producto matches the given query.")

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Producto "{producto.nombre}" actualizado.')
            return redirect('lista')
        else:
            messages.error(request, '❌ Revisa los campos del formulario.')
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'tienda_app/form.html', {
        'form':     form,
        'titulo':   f'Editar: {producto.nombre}',
        'boton':    'Guardar cambios',
        'accion':   'editar',
        'producto': producto,
    })


# ── ELIMINAR ──────────────────────────────────────────────────────────────────
def producto_eliminar(request, pk):
    """Confirmar y eliminar un producto."""
    try:
        # Convertimos el string 'pk' en un ObjectId real de Mongo
        producto = Producto.objects.get(_id=ObjectId(pk))
    except (Producto.DoesNotExist, ValueError):
        raise Http404("No Producto matches the given query.")

    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'🗑️ Producto "{nombre}" eliminado.')
        return redirect('lista')

    return render(request, 'tienda_app/confirmar_eliminar.html', {
        'producto': producto,
    })