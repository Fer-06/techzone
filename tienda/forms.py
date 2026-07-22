from django import forms
from .models import Producto, Categoria


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'slug', 'precio', 'badge', 'descripcion', 'imagen', 'categoria', 'features', 'especificaciones', 'activo']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'features': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ingresa cada característica en una línea'}),
            'especificaciones': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ingresa cada especificación en una línea'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Only superusers can see and edit the 'activo' field
        if user and not user.is_superuser:
            if 'activo' in self.fields:
                del self.fields['activo']
        
        for field_name, field in self.fields.items():
            if field_name == 'activo':
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nombre', 'slug', 'activo']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        # Only superusers can see and edit the 'activo' field
        if user and not user.is_superuser:
            if 'activo' in self.fields:
                del self.fields['activo']
        
        for field_name, field in self.fields.items():
            if field_name == 'activo':
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'
