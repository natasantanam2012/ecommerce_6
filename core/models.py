from django.db import models
from django.contrib.auth.models import User

class Paciente(models.Model):
    doctor = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    notas = models.TextField(blank=True) # Aquí reside la "memoria"

    def __str__(self):
        return self.nombre

class Orden(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    detalle = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Orden para {self.paciente.nombre}"
