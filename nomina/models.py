from django.db import models
from django.db.models import Sum, F
from django.core.validators import MinValueValidator
from decimal import Decimal, ROUND_HALF_UP

IESS_RATE = Decimal('0.0945')  # 9.45% como Decimal para evitar errores

class Empleado(models.Model):
    cedula = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=100)
    sueldo = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    departamento = models.CharField(max_length=100, blank=True, null=True)
    cargo = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.cedula})"


class Nomina(models.Model):
    aniomes = models.CharField(max_length=8, unique=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    tot_ing = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tot_des = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    neto = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"Nómina {self.aniomes}"

    def recalcular_totales(self):
        totales = self.detalles.aggregate(
            total_ing=Sum(F('sueldo') + F('bono')),
            total_des=Sum(F('iess') + F('descuentos') + F('prestamo'))
        )
        self.tot_ing = totales['total_ing'] or Decimal('0.00')
        self.tot_des = totales['total_des'] or Decimal('0.00')
        self.neto = self.tot_ing - self.tot_des
        # actualizar directamente sin llamar save() para evitar recursividad
        Nomina.objects.filter(pk=self.pk).update(
            tot_ing=self.tot_ing,
            tot_des=self.tot_des,
            neto=self.neto
        )


class NominaDetalle(models.Model):
    nomina = models.ForeignKey(Nomina, on_delete=models.CASCADE, related_name="detalles")
    empleado = models.ForeignKey(Empleado, on_delete=models.PROTECT)
    sueldo = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    bono = models.DecimalField(max_digits=10, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    iess = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)
    prestamo = models.DecimalField(max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    descuentos = models.DecimalField(max_digits=12, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    tot_ing = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)
    tot_des = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)
    neto = models.DecimalField(max_digits=12, decimal_places=2, default=0, editable=False)

    # Métodos para admin readonly_fields
    def total_ingresos(self):
        return self.tot_ing
    total_ingresos.short_description = "Total Ingresos"

    def total_descuentos(self):
        return self.tot_des
    total_descuentos.short_description = "Total Descuentos"

    def calcular_campos(self):
        # Convertir a Decimal para evitar errores
        sueldo = Decimal(self.sueldo or 0)
        bono = Decimal(self.bono or 0)
        prestamo = Decimal(self.prestamo or 0)
        descuentos = Decimal(self.descuentos or 0)

        self.tot_ing = (sueldo + bono).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.iess = (sueldo * IESS_RATE).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.tot_des = (self.iess + descuentos + prestamo).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.neto = (self.tot_ing - self.tot_des).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def save(self, *args, **kwargs):
        self.calcular_campos()
        super().save(*args, **kwargs)
        self.nomina.recalcular_totales()

    def __str__(self):
        return f"Detalle {self.empleado} - {self.nomina}"
