from django.contrib import admin
from django.utils.html import format_html
from .models import Producto, Categoria

# Registrar el modelo Categoria
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

# Registrar el modelo Producto con la previsualización de imagen
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria', 'imagen_preview')
    
    def imagen_preview(self, obj):
        if obj.imagen_static:
            # aca finalmente, por fin, se puede colocar la imagen usando el nombre de la imagen, si se llama cosa.png, ponerle tal cual a la hora de crear producto en el admin, si o si la imagen tiene que estar en static/productos
            return format_html('<img src="/static/productos/{}" height="50" />', obj.imagen_static)
        return "No hay imagen"

    imagen_preview.short_description = 'Imagen'