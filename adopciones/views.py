from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .models import Mascota
from .forms import MascotaForm


class MascotaListView(ListView):
    model = Mascota
    template_name = "adopciones/list.html"
    context_object_name = "mascotas"


@method_decorator(login_required, name="dispatch")
class MascotaCreateView(CreateView):
    model = Mascota
    form_class = MascotaForm
    template_name = "adopciones/form.html"
    success_url = reverse_lazy("mascota_list")


@method_decorator(login_required, name="dispatch")
class MascotaUpdateView(UpdateView):
    model = Mascota
    form_class = MascotaForm
    template_name = "adopciones/form.html"
    success_url = reverse_lazy("mascota_list")


@login_required
def mascota_delete(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == "POST":
        mascota.delete()
        return redirect("mascota_list")
    return render(request, "adopciones/confirm_delete.html", {"obj": mascota})
