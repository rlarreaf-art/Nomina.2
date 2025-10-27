# nomina/views.py
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.views.generic.edit import FormMixin
from .models import Empleado, Nomina, NominaDetalle
from .forms import EmpleadoForm, NominaForm, NominaDetalleForm
from . import models
from django.db import models


# -----------------------------
# Sistema Principal
# -----------------------------
class SistemaPrincipalView(TemplateView):
    template_name = 'nomina/inicio.html'

# -----------------------------
# Empleados
# -----------------------------
class EmpleadoListView(ListView):
    model = Empleado
    template_name = 'nomina/listar_empleados.html'
    context_object_name = 'empleados'

class EmpleadoCreateView(CreateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'nomina/empleado_form.html'
    success_url = reverse_lazy('nomina:listar_empleados')

class EmpleadoUpdateView(UpdateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'nomina/empleado_form.html'
    success_url = reverse_lazy('nomina:listar_empleados')

class EmpleadoDeleteView(DeleteView):
    model = Empleado
    template_name = 'nomina/confirm_eliminar_empleado.html'
    success_url = reverse_lazy('nomina:listar_empleados')

# -----------------------------
# Nóminas
# -----------------------------
class NominaListView(ListView):
    model = Nomina
    template_name = 'nomina/listar_nominas.html'
    context_object_name = 'nominas'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_empleados'] = Empleado.objects.count()
        context['promedio_sueldos'] = (Empleado.objects.aggregate(total=models.Sum('sueldo'))['total'] or 0) / max(Empleado.objects.count(), 1)
        context['ultima'] = Nomina.objects.order_by('-id').first()
        if context['ultima']:
            context['detalles_ultima'] = context['ultima'].detalles.all()
            context['total_neto_ultima'] = context['detalles_ultima'].aggregate(total=models.Sum('neto'))['total'] or 0
        else:
            context['detalles_ultima'] = []
            context['total_neto_ultima'] = 0
        return context

class NominaCreateView(CreateView):
    model = Nomina
    form_class = NominaForm
    template_name = 'nomina/nomina_form.html'
    success_url = reverse_lazy('nomina:listar_nominas')

class NominaUpdateView(UpdateView):
    model = Nomina
    form_class = NominaForm
    template_name = 'nomina/nomina_form.html'
    success_url = reverse_lazy('nomina:listar_nominas')

class NominaDeleteView(DeleteView):
    model = Nomina
    template_name = 'nomina/confirm_eliminar_nomina.html'
    success_url = reverse_lazy('nomina:listar_nominas')

# -----------------------------
# Detalles de Nómina
# -----------------------------
class NominaDetalleView(FormMixin, ListView):
    model = NominaDetalle
    template_name = 'nomina/detalle_nomina.html'
    context_object_name = 'detalles'
    form_class = NominaDetalleForm

    def get_queryset(self):
        self.nomina = get_object_or_404(Nomina, pk=self.kwargs['pk'])
        return NominaDetalle.objects.filter(nomina=self.nomina)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['nomina'] = self.nomina
        if 'form' not in context:
            context['form'] = self.get_form()
        return context

    def post(self, request, *args, **kwargs):
        self.nomina = get_object_or_404(Nomina, pk=self.kwargs['pk'])
        form = self.get_form()
        if form.is_valid():
            detalle = form.save(commit=False)
            detalle.nomina = self.nomina
            detalle.save()
            return redirect('nomina:detalle_nomina', pk=self.nomina.pk)
        return self.render_to_response(self.get_context_data(form=form))

class NominaDetalleUpdateView(UpdateView):
    model = NominaDetalle
    form_class = NominaDetalleForm
    template_name = 'nomina/detalle_form_edit.html'

    def get_success_url(self):
        return reverse('nomina:detalle_nomina', kwargs={'pk': self.object.nomina.pk})

class NominaDetalleDeleteView(DeleteView):
    model = NominaDetalle
    template_name = 'nomina/confirm_eliminar_detalle.html'

    def get_success_url(self):
        return reverse('nomina:detalle_nomina', kwargs={'pk': self.object.nomina.pk})
