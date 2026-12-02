from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmpleadoForm
from .models import Empleado


def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, "empleados/lista.html", {"empleados": empleados})


def crear_empleado(request):
    if request.method == "POST":
        form = EmpleadoForm(request.POST, request.FILES)
        if form.is_valid():
            empleado = form.save()
            return redirect("tarjeta", pk=empleado.pk)
    else:
        form = EmpleadoForm()

    return render(request, "empleados/formulario.html", {"form": form})


def tarjeta_empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    return render(request, "empleados/tarjeta.html", {"empleado": empleado})
