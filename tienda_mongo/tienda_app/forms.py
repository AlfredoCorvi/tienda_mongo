from django import forms
from .models import Producto


class ProductoForm(forms.ModelForm):
    class Meta:
        model  = Producto
        fields = ['sku', 'nombre', 'categoria', 'precio', 'stock', 'activo']
        widgets = {
            'sku': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: ELEC-001',
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del producto',
            }),
            'categoria': forms.Select(attrs={
                'class': 'form-select',
            }),
            'precio': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0',
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
                'min': '0',
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                'role': 'switch',
            }),
        }
        labels = {
            'sku':       'SKU (código único)',
            'nombre':    'Nombre del producto',
            'categoria': 'Categoría',
            'precio':    'Precio ($)',
            'stock':     'Unidades en stock',
            'activo':    'Producto activo (visible en tienda)',
        }
