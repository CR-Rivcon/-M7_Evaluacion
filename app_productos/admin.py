from django.contrib import admin
from .models import Categoria, Producto, Etiqueta, DetalleProducto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)
    list_per_page = 20


@admin.register(Etiqueta)
class EtiquetaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre')
    search_fields = ('nombre',)
    list_per_page = 20


class DetalleProductoInline(admin.StackedInline):
    model = DetalleProducto
    can_delete = False
    verbose_name_plural = 'Detalles'
    fields = (('peso', 'material'), ('largo', 'ancho', 'alto'), 'color')


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'categoria', 'fecha_creacion')
    list_filter = ('categoria', 'etiquetas', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion')
    filter_horizontal = ('etiquetas',)
    list_per_page = 20
    date_hierarchy = 'fecha_creacion'
    inlines = [DetalleProductoInline]
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('nombre', 'descripcion', 'precio')
        }),
        ('Categorización', {
            'fields': ('categoria', 'etiquetas')
        }),
    )


@admin.register(DetalleProducto)
class DetalleProductoAdmin(admin.ModelAdmin):
    list_display = ('producto', 'peso', 'largo', 'ancho', 'alto', 'material', 'color')
    search_fields = ('producto__nombre',)
    list_per_page = 20
