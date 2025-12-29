from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from adopciones.api import MascotaViewSet

router = DefaultRouter()
router.register(r"mascotas", MascotaViewSet, basename="mascota")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("adopciones.urls")),  # <-- esto hace que "/" muestre el listado
    path("api/", include(router.urls)),
    path("login/", auth_views.LoginView.as_view(template_name="auth/login.html"), name="login"),
    path("nuam/login/", auth_views.LoginView.as_view(template_name="auth/login.html")),
    path("logout/", auth_views.LogoutView.as_view(next_page="mascota_list"), name="logout"),
]

# Media en desarrollo (para imágenes)
from django.conf import settings
from django.conf.urls.static import static
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
