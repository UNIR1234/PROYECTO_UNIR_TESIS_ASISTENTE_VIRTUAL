from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

# Login con separación de roles
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Redirección según el rol
            if user.is_staff:   # Docentes
                return redirect('docente')
            else:               # Estudiantes
                return redirect('home')
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {'form': form})

# Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# Dashboard estudiante
@login_required
def home(request):
    return render(request, 'estudiante/dashboard.html')


# Dashboard docente
@login_required
def docente(request):
    return render(request, 'docente/dashboard.html')


# Ejemplo de vistas adicionales
@login_required
def temas(request):
    return render(request, 'estudiante/temas.html')

@login_required
def evaluaciones(request):
    return render(request, 'estudiante/evaluaciones.html')

@login_required
def resultados(request):
    return render(request, 'estudiante/resultados.html')

@login_required
def temasDocente(request):
    return render(request, 'docente/temasDocente.html')

@login_required
def progreso(request):
    return render(request, 'docente/progreso.html')

@login_required
def retroalimentacion(request):
    return render(request, 'docente/retroalimentacion.html')
