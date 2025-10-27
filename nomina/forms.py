from django import forms
from .models import Empleado, Nomina, NominaDetalle

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['cedula','nombre','sueldo','departamento','cargo']

class NominaForm(forms.ModelForm):
    class Meta:
        model = Nomina
        fields = ['aniomes']

class NominaDetalleForm(forms.ModelForm):
    class Meta:
        model = NominaDetalle
        fields = ['empleado','sueldo','bono','descuentos','prestamo']
        widgets = {
            'sueldo': forms.NumberInput(attrs={'step': '0.01'}),
            'bono': forms.NumberInput(attrs={'step': '0.01'}),
            'descuentos': forms.NumberInput(attrs={'step': '0.01'}),
            'prestamo': forms.NumberInput(attrs={'step': '0.01'}),
        }
