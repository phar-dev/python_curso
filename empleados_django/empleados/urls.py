from django.urls import path

from . import views

urlpatterns = [
    path("", views.lista_empleados, name="lista"),
    path("nuevo/", views.crear_empleado, name="crear"),
    path("tarjeta/<int:pk>/", views.tarjeta_empleado, name="tarjeta"),
]
