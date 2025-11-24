from django import forms
from .models import Producto, Categoria, Etiqueta, DetalleProducto


class CategoriaForm(forms.ModelForm):
    """Formulario para crear y editar categorías"""
    
    class Meta:
        model = Categoria
        fields = ['nombre', 'descripcion']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de la categoría'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción de la categoría',
                'rows': 3
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'descripcion': 'Descripción',
        }


class EtiquetaForm(forms.ModelForm):
    """Formulario para crear y editar etiquetas"""
    
    class Meta:
        model = Etiqueta
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de la etiqueta'
            }),
        }
        labels = {
            'nombre': 'Nombre',
        }


class DetalleProductoForm(forms.ModelForm):
    """Formulario para los detalles del producto"""
    
    class Meta:
        model = DetalleProducto
        fields = ['peso', 'largo', 'ancho', 'alto', 'material', 'color']
        widgets = {
            'peso': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Peso en kg',
                'step': '0.01'
            }),
            'largo': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Largo en cm',
                'step': '0.01'
            }),
            'ancho': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ancho en cm',
                'step': '0.01'
            }),
            'alto': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Alto en cm',
                'step': '0.01'
            }),
            'material': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Material'
            }),
            'color': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Color'
            }),
        }
        labels = {
            'peso': 'Peso (kg)',
            'largo': 'Largo (cm)',
            'ancho': 'Ancho (cm)',
            'alto': 'Alto (cm)',
            'material': 'Material',
            'color': 'Color',
        }


class ProductoForm(forms.ModelForm):
    """Formulario para crear y editar productos"""
    
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'categoria', 'etiquetas']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción del producto',
                'rows': 4
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Precio',
                'step': '0.01',
                'min': '0'
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-control'
            }),
            'etiquetas': forms.CheckboxSelectMultiple(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'descripcion': 'Descripción',
            'precio': 'Precio',
            'categoria': 'Categoría',
            'etiquetas': 'Etiquetas',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Asegurar que hay categorías disponibles
        if not Categoria.objects.exists():
            self.fields['categoria'].empty_label = "Primero crea una categoría"
