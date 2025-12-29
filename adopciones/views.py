from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages

from .models import Mascota
from .forms import MascotaForm


# LISTADO (público)
class MascotaListView(ListView):
    model = Mascota
    template_name = "adopciones/list.html"
    context_object_name = "mascotas"


# DETALLE (público)
class MascotaDetailView(DetailView):
    model = Mascota
    template_name = "adopciones/detail.html"
    context_object_name = "m"


# CREAR (solo logueados)
@method_decorator(login_required, name="dispatch")
class MascotaCreateView(CreateView):
    model = Mascota
    form_class = MascotaForm
    template_name = "adopciones/form.html"
    success_url = reverse_lazy("mascota_list")

    def form_valid(self, form):
        messages.success(self.request, "✅ Mascota creada con éxito.")
        return super().form_valid(form)


# EDITAR (solo logueados)
@method_decorator(login_required, name="dispatch")
class MascotaUpdateView(UpdateView):
    model = Mascota
    form_class = MascotaForm
    template_name = "adopciones/form.html"
    success_url = reverse_lazy("mascota_list")

    def form_valid(self, form):
        messages.success(self.request, "✏️ Mascota actualizada con éxito.")
        return super().form_valid(form)


# ELIMINAR (solo logueados)
@login_required
def mascota_delete(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)

    if request.method == "POST":
        mascota.delete()
        messages.success(request, "🗑️ Mascota eliminada con éxito.")
        return redirect("mascota_list")

    return render(
        request,
        "adopciones/confirm_delete.html",
        {"obj": mascota}
    )
