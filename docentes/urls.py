from django.urls import path
from . import views

urlpatterns = [
    path('lista-estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('rendimiento/', views.rendimiento, name='rendimiento'),
    path('progreso/', views.progreso, name='progreso'),
    path('retroalimentacion/', views.retroalimentacion, name='retroalimentacion'),
    path('seguimiento/', views.seguimiento, name='seguimiento'),
]