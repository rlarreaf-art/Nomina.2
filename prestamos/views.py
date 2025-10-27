from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView  # ✅ Import correcto
from .models import Prestamo, TipoPrestamo
from .forms import PrestamoForm, TipoPrestamoForm


# -----------------------------
# Vistas para PRÉSTAMOS
# -----------------------------

class PrestamoListView(ListView):
    model = Prestamo
    template_name = 'prestamos/lista_prestamos.html'
    context_object_name = 'prestamos'

    def get_queryset(self):
        queryset = super().get_queryset()
        empleado = self.request.GET.get('empleado')
        tipo = self.request.GET.get('tipo')
        fecha = self.request.GET.get('fecha')

        if empleado:
            queryset = queryset.filter(empleado__nombre__icontains=empleado)
        if tipo:
            queryset = queryset.filter(tipo_prestamo__descripcion__icontains=tipo)
        if fecha:
            queryset = queryset.filter(fecha_prestamo=fecha)
        return queryset


class PrestamoCreateView(CreateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = 'prestamos/nuevo_prestamo.html'
    success_url = reverse_lazy('prestamos:lista_prestamos')


class PrestamoUpdateView(UpdateView):
    model = Prestamo
    form_class = PrestamoForm
    template_name = 'prestamos/editar_prestamo.html'
    success_url = reverse_lazy('prestamos:lista_prestamos')


class PrestamoDeleteView(DeleteView):
    model = Prestamo
    template_name = 'prestamos/eliminar_prestamo.html'
    success_url = reverse_lazy('prestamos:lista_prestamos')


# -----------------------------
# Vistas para TIPOS DE PRÉSTAMO
# -----------------------------

class TipoPrestamoListView(ListView):
    model = TipoPrestamo
    template_name = 'prestamos/lista_tipos.html'
    context_object_name = 'tipos'


class TipoPrestamoCreateView(CreateView):
    model = TipoPrestamo
    form_class = TipoPrestamoForm
    template_name = 'prestamos/form_tipo.html'
    success_url = reverse_lazy('prestamos:lista_tipos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nuevo Tipo de Préstamo'
        return context


class TipoPrestamoUpdateView(UpdateView):
    model = TipoPrestamo
    form_class = TipoPrestamoForm
    template_name = 'prestamos/form_tipo.html'
    success_url = reverse_lazy('prestamos:lista_tipos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Tipo de Préstamo'
        return context


class TipoPrestamoDeleteView(DeleteView):
    model = TipoPrestamo
    template_name = 'prestamos/confirm_eliminar_tipo.html'
    success_url = reverse_lazy('prestamos:lista_tipos')
