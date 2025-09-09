from django.contrib import admin
from django.urls import path, include
from .views import (
    home, login_view, logout_view,
    docente, progreso, retroalimentacion, temasDocente,
    temas, evaluaciones, resultados,calificacionesFinales
)

urlpatterns = [
    # Admin de Django
    path("admin/", admin.site.urls),

    # Página principal (dashboard estudiantes)
    path("", home, name="home"),

    # Auth
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),

    # Rutas estudiante
    path("temas/", temas, name="temas"),
    path("evaluaciones/", evaluaciones, name="evaluaciones"),
    path("resultados/", resultados, name="resultados"),

    # Rutas docente
    path("docente/", docente, name="docente"),
    path("temasDocente/", temasDocente, name="temasDocente"),
    path("progreso/", progreso, name="progreso"),
    path("retroalimentacion/", retroalimentacion, name="retroalimentacion"),

    # Dashboard nuevo de la app docentes
    path("docentes/", include("docentes.urls")),  #  importante
        path("calificacionesFinales/",calificacionesFinales,name="calificacionesFinales"),
]
