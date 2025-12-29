from django.urls import path
from . import views

urlpatterns = [
    path("", views.MascotaListView.as_view(), name="mascota_list"),
    path("mascota/<int:pk>/", views.MascotaDetailView.as_view(), name="mascota_detail"),
    path("nueva/", views.MascotaCreateView.as_view(), name="mascota_create"),
    path("<int:pk>/editar/", views.MascotaUpdateView.as_view(), name="mascota_update"),
    path("<int:pk>/eliminar/", views.mascota_delete, name="mascota_delete"),
]
