from django.db import models

class Mascota(models.Model):
    nombre = models.CharField(max_length=80)
    raza = models.CharField(max_length=80, blank=True)
    edad = models.PositiveIntegerField(default=0)
    estado = models.CharField(
        max_length=20,
        choices=[("disponible", "Disponible"), ("adoptado", "Adoptado")],
        default="disponible",
    )
    imagen = models.ImageField(upload_to="mascotas/", blank=True, null=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre
