from django.shortcuts import render
from .models import Producto, Categoria

def pagina_principal(request):
    productos_aleatorios = Producto.objects.all().order_by('?') 
    return render(request, 'Principal.html', {'productos': productos_aleatorios})

def category1(request):
    productos = Producto.objects.all() 
    return render(request, 'Category1.html', {'productos': productos})

def contacto(request):
    return render(request, 'Contacto.html')

def detalle_producto(request, pk):
    producto = Producto.objects.filter(pk=pk).first()
    
    if producto is None:
        return render(request, 'Category1.html')
    
    return render(request, 'DetallesProducto.html', {'producto': producto})