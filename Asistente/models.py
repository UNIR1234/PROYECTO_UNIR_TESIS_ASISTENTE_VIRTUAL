# Asistente/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('docente', 'Docente'),
        ('estudiante', 'Estudiante'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='estudiante')

    def __str__(self):
        return f"{self.username} ({self.role})"

    class Meta:
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"
