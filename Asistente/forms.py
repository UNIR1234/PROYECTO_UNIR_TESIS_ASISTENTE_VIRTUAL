from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Docente

class DocenteRegistroForm(UserCreationForm):
    class Meta:
        model = Docente
        fields = ["username", "email", "especialidad", "telefono", "password1", "password2"]

class DocenteLoginForm(AuthenticationForm):
    class Meta:
        model = Docente
        fields = ["username", "password"]
