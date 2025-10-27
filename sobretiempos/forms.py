from django import forms
from .models import Sobretiempo, TipoSobretiempo

class SobretiempoForm(forms.ModelForm):
    class Meta:
        model = Sobretiempo
        # ⚠ No incluimos 'valor' porque se calcula automáticamente
        fields = ['empleado', 'tipo_sobretiempo', 'fecha_registro', 'numero_horas']
        widgets = {
            'fecha_registro': forms.DateInput(attrs={'type': 'date'}),
        }

class TipoSobretiempoForm(forms.ModelForm):
    class Meta:
        model = TipoSobretiempo
        fields = ['codigo', 'descripcion', 'factor']
        widgets = {
            'factor': forms.NumberInput(attrs={'step': '0.01'}),
        }
