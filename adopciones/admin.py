from django.contrib import admin
from .models import Mascota


@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "raza", "edad", "estado")
    search_fields = ("nombre", "raza")
    list_filter = ("estado",)
    ordering = ("id",)
