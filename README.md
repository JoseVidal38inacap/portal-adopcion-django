# 🐾 Portal de Adopción de Mascotas

Proyecto web desarrollado con **Django** y **Django REST Framework** para la gestión de mascotas en adopción.

El sistema permite administrar mascotas mediante una interfaz web amigable, autenticación de usuarios, panel administrativo y una API REST funcional.

---

## ✨ Características principales

- 📋 Listado de mascotas (página principal)
- ➕ Crear, ✏️ editar y ❌ eliminar mascotas (CRUD)
- 🔐 Sistema de login y logout
- 🛠️ Panel de administración Django personalizado


---

## 🧰 Tecnologías utilizadas

- Python 3
- Django
- Django REST Framework
- SQLite (base de datos)
- HTML + CSS
- Git / GitHub

---

## ⚙️ Instalación y ejecución (Windows)

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/JoseVidal38inacap/portal-adopcion-django.git
cd portal-adopcion-django

## Crear y activar entorno virtual
py -m venv .venv
.\.venv\Scripts\Activate.ps1

## Instalar dependencias
py -m pip install --upgrade pip
py -m pip install -r requirements.txt

## Migraciones de base de datos
py manage.py makemigrations
py manage.py migrate

## Rutas importantes
- Sitio principal:
http://127.0.0.1:8000/
- Crear mascota:
http://127.0.0.1:8000/nueva/
- Login:
http://127.0.0.1:8000/login/
- Admin:
http://127.0.0.1:8000/admin/
- API REST:
http://127.0.0.1:8000/api/mascotas/