from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from .models import Producto, Categoria, Etiqueta, DetalleProducto
from .forms import ProductoForm, CategoriaForm, EtiquetaForm, DetalleProductoForm


# ==================== PÁGINA DE INICIO ====================

def index(request):
    """Página de bienvenida con resumen del sistema"""
    context = {
        'total_productos': Producto.objects.count(),
        'total_categorias': Categoria.objects.count(),
        'total_etiquetas': Etiqueta.objects.count(),
    }
    return render(request, 'index.html', context)


# ==================== VISTAS DE PRODUCTOS ====================

def lista_productos(request):
    """Lista todos los productos con sus relaciones"""
    productos = Producto.objects.select_related('categoria').prefetch_related('etiquetas').all()
    context = {
        'productos': productos,
    }
    return render(request, 'productos/lista.html', context)


def detalle_producto(request, id):
    """Muestra todos los detalles de un producto"""
    producto = get_object_or_404(Producto, id=id)
    try:
        detalle = producto.detalle
    except DetalleProducto.DoesNotExist:
        detalle = None
    
    context = {
        'producto': producto,
        'detalle': detalle,
    }
    return render(request, 'productos/detalle.html', context)


@transaction.atomic
def crear_producto(request):
    """Crea un nuevo producto con sus detalles"""
    if request.method == 'POST':
        producto_form = ProductoForm(request.POST)
        detalle_form = DetalleProductoForm(request.POST)
        
        if producto_form.is_valid() and detalle_form.is_valid():
            # Guardar producto
            producto = producto_form.save()
            
            # Guardar detalles si hay datos
            if any([detalle_form.cleaned_data.get(field) for field in ['peso', 'largo', 'ancho', 'alto', 'material', 'color']]):
                detalle = detalle_form.save(commit=False)
                detalle.producto = producto
                detalle.save()
            
            messages.success(request, f'Producto "{producto.nombre}" creado exitosamente.')
            return redirect('productos:detalle_producto', id=producto.id)
    else:
        producto_form = ProductoForm()
        detalle_form = DetalleProductoForm()
    
    context = {
        'producto_form': producto_form,
        'detalle_form': detalle_form,
        'titulo': 'Crear Producto',
        'boton': 'Crear',
    }
    return render(request, 'productos/crear.html', context)


@transaction.atomic
def editar_producto(request, id):
    """Edita un producto existente"""
    producto = get_object_or_404(Producto, id=id)
    
    try:
        detalle = producto.detalle
    except DetalleProducto.DoesNotExist:
        detalle = None
    
    if request.method == 'POST':
        producto_form = ProductoForm(request.POST, instance=producto)
        detalle_form = DetalleProductoForm(request.POST, instance=detalle)
        
        if producto_form.is_valid() and detalle_form.is_valid():
            producto = producto_form.save()
            
            # Guardar o crear detalles
            if any([detalle_form.cleaned_data.get(field) for field in ['peso', 'largo', 'ancho', 'alto', 'material', 'color']]):
                detalle = detalle_form.save(commit=False)
                detalle.producto = producto
                detalle.save()
            
            messages.success(request, f'Producto "{producto.nombre}" actualizado exitosamente.')
            return redirect('productos:detalle_producto', id=producto.id)
    else:
        producto_form = ProductoForm(instance=producto)
        detalle_form = DetalleProductoForm(instance=detalle)
    
    context = {
        'producto_form': producto_form,
        'detalle_form': detalle_form,
        'producto': producto,
        'titulo': 'Editar Producto',
        'boton': 'Guardar',
    }
    return render(request, 'productos/editar.html', context)


def eliminar_producto(request, id):
    """Elimina un producto con confirmación"""
    producto = get_object_or_404(Producto, id=id)
    
    if request.method == 'POST':
        nombre = producto.nombre
        producto.delete()
        messages.success(request, f'Producto "{nombre}" eliminado exitosamente.')
        return redirect('productos:lista_productos')
    
    context = {
        'producto': producto,
    }
    return render(request, 'productos/eliminar.html', context)


# ==================== VISTAS DE CATEGORÍAS ====================

def lista_categorias(request):
    """Lista todas las categorías"""
    categorias = Categoria.objects.all()
    context = {
        'categorias': categorias,
    }
    return render(request, 'categorias/lista.html', context)


def crear_categoria(request):
    """Crea una nueva categoría"""
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'Categoría "{categoria.nombre}" creada exitosamente.')
            return redirect('productos:lista_categorias')
    else:
        form = CategoriaForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Categoría',
        'boton': 'Crear',
    }
    return render(request, 'categorias/formulario.html', context)


def editar_categoria(request, id):
    """Edita una categoría existente"""
    categoria = get_object_or_404(Categoria, id=id)
    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, f'Categoría "{categoria.nombre}" actualizada exitosamente.')
            return redirect('productos:lista_categorias')
    else:
        form = CategoriaForm(instance=categoria)
    
    context = {
        'form': form,
        'categoria': categoria,
        'titulo': 'Editar Categoría',
        'boton': 'Guardar',
    }
    return render(request, 'categorias/formulario.html', context)


def eliminar_categoria(request, id):
    """Elimina una categoría con confirmación"""
    categoria = get_object_or_404(Categoria, id=id)
    
    if request.method == 'POST':
        nombre = categoria.nombre
        try:
            categoria.delete()
            messages.success(request, f'Categoría "{nombre}" eliminada exitosamente.')
        except Exception as e:
            messages.error(request, f'No se puede eliminar la categoría porque tiene productos asociados.')
        return redirect('productos:lista_categorias')
    
    context = {
        'categoria': categoria,
        'productos_count': categoria.productos.count(),
    }
    return render(request, 'categorias/eliminar.html', context)


# ==================== VISTAS DE ETIQUETAS ====================

def lista_etiquetas(request):
    """Lista todas las etiquetas"""
    etiquetas = Etiqueta.objects.all()
    context = {
        'etiquetas': etiquetas,
    }
    return render(request, 'etiquetas/lista.html', context)


def crear_etiqueta(request):
    """Crea una nueva etiqueta"""
    if request.method == 'POST':
        form = EtiquetaForm(request.POST)
        if form.is_valid():
            etiqueta = form.save()
            messages.success(request, f'Etiqueta "{etiqueta.nombre}" creada exitosamente.')
            return redirect('productos:lista_etiquetas')
    else:
        form = EtiquetaForm()
    
    context = {
        'form': form,
        'titulo': 'Crear Etiqueta',
        'boton': 'Crear',
    }
    return render(request, 'etiquetas/formulario.html', context)


def editar_etiqueta(request, id):
    """Edita una etiqueta existente"""
    etiqueta = get_object_or_404(Etiqueta, id=id)
    
    if request.method == 'POST':
        form = EtiquetaForm(request.POST, instance=etiqueta)
        if form.is_valid():
            etiqueta = form.save()
            messages.success(request, f'Etiqueta "{etiqueta.nombre}" actualizada exitosamente.')
            return redirect('productos:lista_etiquetas')
    else:
        form = EtiquetaForm(instance=etiqueta)
    
    context = {
        'form': form,
        'etiqueta': etiqueta,
        'titulo': 'Editar Etiqueta',
        'boton': 'Guardar',
    }
    return render(request, 'etiquetas/formulario.html', context)


def eliminar_etiqueta(request, id):
    """Elimina una etiqueta con confirmación"""
    etiqueta = get_object_or_404(Etiqueta, id=id)
    
    if request.method == 'POST':
        nombre = etiqueta.nombre
        etiqueta.delete()
        messages.success(request, f'Etiqueta "{nombre}" eliminada exitosamente.')
        return redirect('productos:lista_etiquetas')
    
    context = {
        'etiqueta': etiqueta,
        'productos_count': etiqueta.productos.count(),
    }
    return render(request, 'etiquetas/eliminar.html', context)
