from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Producto, Categoria

def home(request):
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'home.html', {
        'productos': productos,
        'categorias': categorias
    })

def categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria)
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html', {
        'categoria': categoria,
        'productos': productos,
        'categorias': categorias
    })

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    categorias = Categoria.objects.all()
    return render(request, 'detalle_producto.html', {
        'producto': producto,
        'categorias': categorias
    })

# ← ESTA FUNCIÓN DEBE ESTAR PRESENTE
def buscar(request):
    query = request.GET.get('q', '')
    productos = Producto.objects.all()
    categorias = Categoria.objects.all()
    
    if query:
        productos = productos.filter(
            Q(nombre__icontains=query) |
            Q(descripcion__icontains=query) |
            Q(marca__icontains=query) |
            Q(categoria__nombre__icontains=query)
        )
    
    return render(request, 'buscar.html', {
        'productos': productos,
        'categorias': categorias,
        'query': query,
        'resultados_count': productos.count()
    })