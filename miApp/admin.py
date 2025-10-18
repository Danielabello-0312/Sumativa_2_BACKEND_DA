from django.contrib import admin
from .models import Categoria, Producto

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre']
    list_display_links = ['nombre']

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'precio', 'stock', 'marca', 'categoria']
    list_display_links = ['nombre']
    list_filter = ['categoria', 'marca']
    search_fields = ['nombre', 'descripcion']