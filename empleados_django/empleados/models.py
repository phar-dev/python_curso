from django.db import models


class Empleado(models.Model):
    """Datos de un empleado. Cada empleado tendrá su tarjeta de identificación."""

    nombre = models.CharField(max_length=60)
    apellido = models.CharField(max_length=60)
    puesto = models.CharField(max_length=80)
    departamento = models.CharField(max_length=80)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)
    fecha_ingreso = models.DateField()
    foto = models.ImageField(upload_to="avatares/", blank=True, null=True)

    def __str__(self):
        # Así se verá el empleado en el admin y en la consola
        return f"{self.nombre} {self.apellido}"

    @property
    def numero_empleado(self):
        # Propiedad calculada: no se guarda en la base de datos
        # Ejemplo: si el id es 1, devuelve "EMP-0001"
        return f"EMP-{self.id:04d}"
