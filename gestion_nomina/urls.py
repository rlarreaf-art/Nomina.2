# gestion_nomina/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from nomina.views import SistemaPrincipalView  # ✅ importa la clase correcta

urlpatterns = [
    path('admin/', admin.site.urls),

    # Login y Logout
    path('', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),

    # Página principal después del login (ahora con CBV)
    path('inicio/', SistemaPrincipalView.as_view(), name='inicio'),

    # URLs de la app nomina
    path('nomina/', include('nomina.urls', namespace='nomina')),

    # URLs de la app usuarios
    path('usuarios/', include('usuarios.urls', namespace='usuarios')),

    # URLs de préstamos
     path('prestamos/', include(('prestamos.urls', 'prestamos'), namespace='prestamos')),

      # URLs de Sobretiempo
     path('sobretiempo/', include(('sobretiempos.urls', 'sobretiempo'), namespace='sobretiempo')),
]
