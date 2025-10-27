from django.urls import path
from .views import (
    SobretiempoListView, SobretiempoCreateView, SobretiempoUpdateView, SobretiempoDeleteView,
    TipoSobretiempoListView, TipoSobretiempoCreateView, TipoSobretiempoUpdateView, TipoSobretiempoDeleteView
)

app_name = 'sobretiempo'

urlpatterns = [
    path('', SobretiempoListView.as_view(), name='lista_sobretiempo'),
    path('nuevo/', SobretiempoCreateView.as_view(), name='nuevo_sobretiempo'),
    path('editar/<int:pk>/', SobretiempoUpdateView.as_view(), name='editar_sobretiempo'),
    path('eliminar/<int:pk>/', SobretiempoDeleteView.as_view(), name='eliminar_sobretiempo'),

    path('tipos/', TipoSobretiempoListView.as_view(), name='lista_tipos'),
    path('tipos/nuevo/', TipoSobretiempoCreateView.as_view(), name='nuevo_tipo'),
    path('tipos/editar/<int:pk>/', TipoSobretiempoUpdateView.as_view(), name='editar_tipo'),
    path('tipos/eliminar/<int:pk>/', TipoSobretiempoDeleteView.as_view(), name='eliminar_tipo'),
]
