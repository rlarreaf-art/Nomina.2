from django.db import models
from nomina.models import Empleado

# Modelo TipoSobretiempo
class TipoSobretiempo(models.Model):
    codigo = models.CharField(max_length=10)  # Ej: "H50", "H100"
    descripcion = models.CharField(max_length=100)  # Ej: "Horas al 50%", "Horas al 100%"
    factor = models.DecimalField(max_digits=4, decimal_places=2)  # Ej: 1.50, 2.00

    def __str__(self):
        return self.descripcion

# Modelo Sobretiempo
class Sobretiempo(models.Model):
    empleado = models.ForeignKey(Empleado, on_delete=models.CASCADE)
    fecha_registro = models.DateField()
    tipo_sobretiempo = models.ForeignKey(TipoSobretiempo, on_delete=models.CASCADE)
    numero_horas = models.DecimalField(max_digits=6, decimal_places=2)
    valor = models.DecimalField(max_digits=10, decimal_places=2, editable=False)  # ⚠ editable=False

    HORAS_MENSUALES = 240  # Por defecto

    def save(self, *args, **kwargs):
        # Calcular valor automáticamente
        if self.empleado and self.tipo_sobretiempo:
            sueldo_mensual = self.empleado.sueldo  # Debe existir en Empleado
            factor = self.tipo_sobretiempo.factor
            self.valor = (sueldo_mensual / self.HORAS_MENSUALES) * self.numero_horas * factor
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.empleado.nombre} - {self.tipo_sobretiempo.descripcion} ({self.numero_horas} h)"
