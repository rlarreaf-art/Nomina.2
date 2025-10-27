from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView   # ✅ Import correcto
from .models import Sobretiempo, TipoSobretiempo
from .forms import SobretiempoForm, TipoSobretiempoForm


# -----------------------------
# Vistas para PRÉSTAMOS
# -----------------------------

class SobretiempoListView(ListView):
    model = Sobretiempo
    template_name = 'sobretiempo/lista_sobretiempo.html'
    context_object_name = 'sobretiempo'

    def get_queryset(self):
        queryset = super().get_queryset()
        empleado = self.request.GET.get('empleado')
        tipo = self.request.GET.get('tipo')
        fecha = self.request.GET.get('fecha')

        if empleado:
            queryset = queryset.filter(empleado__nombre__icontains=empleado)
        if tipo:
            queryset = queryset.filter(tipo_sobretiempo__descripcion__icontains=tipo)
        if fecha:
            queryset = queryset.filter(fecha_registro=fecha)
        return queryset


class SobretiempoCreateView(CreateView):
    model = Sobretiempo
    form_class = SobretiempoForm
    template_name = 'sobretiempo/nuevo_sobretiempo.html'
    success_url = reverse_lazy('sobretiempo:lista_sobretiempo')


class SobretiempoUpdateView(UpdateView):
    model = Sobretiempo
    form_class = SobretiempoForm
    template_name = 'sobretiempo/editar_sobretiempo.html'
    success_url = reverse_lazy('sobretiempo:lista_sobretiempo')


class SobretiempoDeleteView(DeleteView):
    model = Sobretiempo
    template_name = 'sobretiempo/eliminar_sobretiempo.html'
    success_url = reverse_lazy('sobretiempo:lista_sobretiempo')


# -----------------------------
# Vistas para TIPOS DE PRÉSTAMO
# -----------------------------

class TipoSobretiempoListView(ListView):
    model = TipoSobretiempo
    template_name = 'sobretiempo/lista_tipos.html'
    context_object_name = 'tipos'


class TipoSobretiempoCreateView(CreateView):
    model = TipoSobretiempo
    form_class = TipoSobretiempoForm
    template_name = 'sobretiempo/form_tipo.html'
    success_url = reverse_lazy('sobretiempo:lista_tipos')

    def get_context_data(self, **kwargs): 
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nuevo Tipo de Hora Extra'
        return context


class TipoSobretiempoUpdateView(UpdateView):
    model = TipoSobretiempo
    form_class = TipoSobretiempoForm
    template_name = 'sobretiempo/form_tipo.html'
    success_url = reverse_lazy('sobretiempo:lista_tipos')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Tipo de Préstamo'
        return context


class TipoSobretiempoDeleteView(DeleteView):
    model = TipoSobretiempo
    template_name = 'sobretiempo/confirm_eliminar_tipo.html'
    success_url = reverse_lazy('sobretiempo:lista_tipos')
