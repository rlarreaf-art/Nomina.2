from django.urls import path
from . import views

app_name = 'nomina'

urlpatterns = [
    path('', views.SistemaPrincipalView.as_view(), name='sistema_principal'),
   

    # Empleados
    path('empleados/', views.EmpleadoListView.as_view(), name='listar_empleados'),
    path('empleados/nuevo/', views.EmpleadoCreateView.as_view(), name='crear_empleado'),
    path('empleados/<int:pk>/editar/', views.EmpleadoUpdateView.as_view(), name='editar_empleado'),
    path('empleados/<int:pk>/eliminar/', views.EmpleadoDeleteView.as_view(), name='eliminar_empleado'),

    # Nóminas
    path('nominas/', views.NominaListView.as_view(), name='listar_nominas'),
    path('nominas/nueva/', views.NominaCreateView.as_view(), name='crear_nomina'),
    path('nominas/<int:pk>/editar/', views.NominaUpdateView.as_view(), name='editar_nomina'),
    path('nominas/<int:pk>/eliminar/', views.NominaDeleteView.as_view(), name='eliminar_nomina'),

    # Detalles de nómina
    path('nominas/<int:pk>/detalle/', views.NominaDetalleView.as_view(), name='detalle_nomina'),
    path('detalle/<int:pk>/editar/', views.NominaDetalleUpdateView.as_view(), name='editar_detalle_nomina'),
    path('detalle/<int:pk>/eliminar/', views.NominaDetalleDeleteView.as_view(), name='eliminar_detalle_nomina'),
]
