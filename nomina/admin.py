from django.contrib import admin
from .models import Empleado, Nomina, NominaDetalle

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('cedula', 'nombre', 'sueldo', 'departamento', 'cargo')
    search_fields = ('cedula', 'nombre')

class NominaDetalleInline(admin.TabularInline):
    model = NominaDetalle
    extra = 0
    readonly_fields = ('tot_ing','iess','tot_des','neto')

@admin.register(Nomina)
class NominaAdmin(admin.ModelAdmin):
    list_display = ('aniomes','fecha_creacion','tot_ing','tot_des','neto')
    inlines = [NominaDetalleInline]
    
@admin.register(NominaDetalle)
class NominaDetalleAdmin(admin.ModelAdmin):
    list_display = ('empleado', 'sueldo', 'bono', 'iess', 'prestamo', 'descuentos', 'tot_ing', 'tot_des', 'neto')
    search_fields = ('empleado__nombre',)
    readonly_fields = ('tot_ing', 'tot_des', 'neto')