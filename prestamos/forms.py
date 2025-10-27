from django import forms
from .models import Prestamo, TipoPrestamo

class PrestamoForm(forms.ModelForm):
    class Meta:
        model = Prestamo
        fields = [
            'empleado', 
            'tipo_prestamo',
            'fecha_prestamo',
            'monto',
            'numero_cuotas',
        ]
        widgets = {
            'fecha_prestamo': forms.DateInput(attrs={'type': 'date'}),
        }

class TipoPrestamoForm(forms.ModelForm):
    class Meta:
        model = TipoPrestamo
        fields = ['descripcion', 'tasa']
        widgets = {
            'tasa': forms.NumberInput(attrs={'step': '0.01'}),
        }