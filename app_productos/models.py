from django.db import models


class Categoria(models.Model):
    """Modelo para categorías de productos"""
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
    
    def __str__(self):
        return self.nombre


class Etiqueta(models.Model):
    """Modelo para etiquetas de productos"""
    nombre = models.CharField(max_length=50, unique=True)
    
    class Meta:
        verbose_name = 'Etiqueta'
        verbose_name_plural = 'Etiquetas'
    
    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """Modelo para productos"""
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Relación Muchos a Uno: Muchos productos pertenecen a una categoría
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name='productos'
    )
    
    # Relación Muchos a Muchos: Un producto puede tener múltiples etiquetas
    etiquetas = models.ManyToManyField(
        Etiqueta,
        related_name='productos',
        blank=True
    )
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return self.nombre


class DetalleProducto(models.Model):
    """Modelo para detalles específicos de productos (Relación Uno a Uno)"""
    # Relación Uno a Uno: Cada producto tiene un único conjunto de detalles
    producto = models.OneToOneField(
        Producto,
        on_delete=models.CASCADE,
        related_name='detalle',
        primary_key=True
    )
    
    # Campos de detalles
    peso = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text='Peso en kilogramos',
        blank=True,
        null=True
    )
    largo = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text='Largo en centímetros',
        blank=True,
        null=True
    )
    ancho = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text='Ancho en centímetros',
        blank=True,
        null=True
    )
    alto = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text='Alto en centímetros',
        blank=True,
        null=True
    )
    material = models.CharField(max_length=100, blank=True, null=True)
    color = models.CharField(max_length=50, blank=True, null=True)
    
    class Meta:
        verbose_name = 'Detalle del Producto'
        verbose_name_plural = 'Detalles de Productos'
    
    def __str__(self):
        return f'Detalles de {self.producto.nombre}'
