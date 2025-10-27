from django.urls import path
from .views import (
    PrestamoListView,PrestamoCreateView, PrestamoUpdateView, PrestamoDeleteView,
    TipoPrestamoListView, TipoPrestamoCreateView, TipoPrestamoUpdateView, TipoPrestamoDeleteView
)

app_name = 'prestamos'

urlpatterns = [
    path('', PrestamoListView.as_view(), name='lista_prestamos'),
    path('nuevo/', PrestamoCreateView.as_view(), name='nuevo_prestamo'),
    path('editar/<int:pk>/', PrestamoUpdateView.as_view(), name='editar_prestamo'),
    path('eliminar/<int:pk>/', PrestamoDeleteView.as_view(), name='eliminar_prestamo'),

    path('tipos/', TipoPrestamoListView.as_view(), name='lista_tipos'),
    path('tipos/nuevo/', TipoPrestamoCreateView.as_view(), name='nuevo_tipo'),
    path('tipos/editar/<int:pk>/', TipoPrestamoUpdateView.as_view(), name='editar_tipo'),
    path('tipos/eliminar/<int:pk>/', TipoPrestamoDeleteView.as_view(), name='eliminar_tipo'),
]
