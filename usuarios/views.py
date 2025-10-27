# usuarios/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistroUsuarioForm  # Importa tu formulario personalizado

@login_required
def perfil(request):
    return render(request, 'usuarios/perfil.html')

def registro(request):
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)  # Usamos el formulario personalizado
        if form.is_valid():
            form.save()  # Guarda el usuario en la base de datos
            messages.success(request, "Usuario registrado correctamente")
            return redirect('login')  # Redirige al login
        else:
            messages.error(request, "Corrige los errores en el formulario")
    else:
        form = RegistroUsuarioForm()  # Formulario vacío para GET
    
    return render(request, 'usuarios/registro.html', {'form': form})
