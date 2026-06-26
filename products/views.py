from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.cache import never_cache

from .forms import ProductoForm
from .models import Categoria, Producto, Orden, ItemOrden


def es_administrador(user):
    return user.is_staff


def obtener_carrito(request):
    return request.session.get('carrito', {})


def guardar_carrito(request, carrito):
    request.session['carrito'] = carrito
    request.session.modified = True


def preparar_carrito(carrito):
    productos_ids = [int(producto_id) for producto_id in carrito.keys()]
    productos = Producto.objects.filter(
        id__in=productos_ids,
        activo=True
    ).select_related('categoria')

    items = []
    total = Decimal('0.00')

    for producto in productos:
        producto_id = str(producto.id)
        cantidad = int(carrito.get(producto_id, 0))

        if cantidad <= 0:
            continue

        subtotal = producto.precio * cantidad
        total += subtotal

        items.append({
            'producto': producto,
            'cantidad': cantidad,
            'subtotal': subtotal,
        })

    return items, total


@never_cache
@login_required
def product_list(request):
    productos = Producto.objects.select_related('categoria').order_by('nombre')
    categorias = Categoria.objects.order_by('nombre')

    search = request.GET.get('q', '').strip()
    categoria_id = request.GET.get('categoria', '').strip()
    estado = request.GET.get('estado', '').strip()

    if search:
        productos = productos.filter(
            Q(nombre__icontains=search) | Q(descripcion__icontains=search)
        )

    categoria_id_int = int(categoria_id) if categoria_id.isdigit() else None

    if categoria_id_int is not None:
        productos = productos.filter(categoria_id=categoria_id_int)

    if estado == 'activos':
        productos = productos.filter(activo=True)
    elif estado == 'inactivos':
        productos = productos.filter(activo=False)

    context = {
        'productos': productos,
        'categorias': categorias,
        'search': search,
        'categoria_id': categoria_id,
        'categoria_id_int': categoria_id_int,
        'estado': estado,
    }

    return render(request, 'products/product_list.html', context)


@never_cache
@login_required
@user_passes_test(es_administrador)
def product_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado correctamente.')
            return redirect('product_list')

        messages.error(request, 'Revisa los datos del formulario.')
    else:
        form = ProductoForm()

    return render(request, 'products/product_form.html', {
        'form': form,
        'titulo': 'Crear producto'
    })


@never_cache
@login_required
@user_passes_test(es_administrador)
def product_edit(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)

        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado correctamente.')
            return redirect('product_list')

        messages.error(request, 'Revisa los datos del formulario.')
    else:
        form = ProductoForm(instance=producto)

    return render(request, 'products/product_form.html', {
        'form': form,
        'titulo': 'Editar producto'
    })


@never_cache
@login_required
@user_passes_test(es_administrador)
def product_delete(request, id):
    producto = get_object_or_404(Producto, id=id)

    if request.method == 'POST':
        producto.delete()
        messages.success(request, 'Producto eliminado correctamente.')
        return redirect('product_list')

    return render(request, 'products/product_confirm_delete.html', {
        'producto': producto
    })


@never_cache
@login_required
def cart_detail(request):
    carrito = obtener_carrito(request)
    items, total = preparar_carrito(carrito)

    return render(request, 'products/cart_detail.html', {
        'items': items,
        'total': total,
    })


@login_required
def cart_add(request, id):
    producto = get_object_or_404(Producto, id=id, activo=True)

    if request.method != 'POST':
        return redirect('product_list')

    cantidad = int(request.POST.get('cantidad', 1))

    if cantidad <= 0:
        messages.error(request, 'La cantidad debe ser mayor que cero.')
        return redirect('product_list')

    carrito = obtener_carrito(request)
    producto_id = str(producto.id)
    cantidad_actual = int(carrito.get(producto_id, 0))
    nueva_cantidad = cantidad_actual + cantidad

    if nueva_cantidad > producto.stock:
        messages.error(request, f'No hay stock suficiente para {producto.nombre}.')
        return redirect('product_list')

    carrito[producto_id] = nueva_cantidad
    guardar_carrito(request, carrito)

    messages.success(request, f'{producto.nombre} agregado al carrito.')
    return redirect('product_list')


@login_required
def cart_update(request, id):
    producto = get_object_or_404(Producto, id=id, activo=True)

    if request.method != 'POST':
        return redirect('cart_detail')

    cantidad = int(request.POST.get('cantidad', 1))
    carrito = obtener_carrito(request)
    producto_id = str(producto.id)

    if cantidad <= 0:
        carrito.pop(producto_id, None)
        messages.success(request, 'Producto eliminado del carrito.')
    elif cantidad > producto.stock:
        messages.error(request, f'No hay stock suficiente para {producto.nombre}.')
    else:
        carrito[producto_id] = cantidad
        messages.success(request, 'Cantidad actualizada.')

    guardar_carrito(request, carrito)
    return redirect('cart_detail')


@login_required
def cart_remove(request, id):
    producto = get_object_or_404(Producto, id=id)
    carrito = obtener_carrito(request)
    producto_id = str(producto.id)

    carrito.pop(producto_id, None)
    guardar_carrito(request, carrito)

    messages.success(request, 'Producto eliminado del carrito.')
    return redirect('cart_detail')


@never_cache
@login_required
def checkout_confirm(request):
    carrito = obtener_carrito(request)
    items, total = preparar_carrito(carrito)

    if not items:
        messages.error(request, 'El carrito está vacío.')
        return redirect('product_list')

    if request.method == 'POST':
        with transaction.atomic():
            orden = Orden.objects.create(
                usuario=request.user,
                total=total,
                estado='confirmada'
            )

            for item in items:
                producto = item['producto']
                cantidad = item['cantidad']

                producto_actualizado = Producto.objects.select_for_update().get(
                    id=producto.id
                )

                if cantidad > producto_actualizado.stock:
                    messages.error(
                        request,
                        f'No hay stock suficiente para {producto_actualizado.nombre}.'
                    )
                    return redirect('cart_detail')

                ItemOrden.objects.create(
                    orden=orden,
                    producto=producto_actualizado,
                    cantidad=cantidad,
                    precio_unitario=producto_actualizado.precio
                )

                producto_actualizado.stock -= cantidad
                producto_actualizado.save()

            guardar_carrito(request, {})

        messages.success(
            request,
            f'Compra confirmada. Orden #{orden.id} registrada correctamente.'
        )
        return redirect('order_success', orden_id=orden.id)

    return render(request, 'products/checkout_confirm.html', {
        'items': items,
        'total': total,
    })


@never_cache
@login_required
def order_success(request, orden_id):
    ordenes = Orden.objects.prefetch_related('items__producto')

    if request.user.is_staff:
        orden = get_object_or_404(ordenes, id=orden_id)
    else:
        orden = get_object_or_404(
            ordenes,
            id=orden_id,
            usuario=request.user
        )

    return render(request, 'products/order_success.html', {
        'orden': orden,
    })