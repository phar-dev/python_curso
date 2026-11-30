# Empleados

Práctica de Django: se llena un formulario con los datos de un empleado y,
al guardar, se muestra su tarjeta de identificación.

## Cómo ejecutarlo

Desde esta carpeta (`empleados_django`):

```bash
source ../.venv/bin/activate   # activar el entorno virtual
python manage.py migrate       # crear las tablas (solo la primera vez)
python manage.py runserver     # arrancar el servidor
```

Abre <http://127.0.0.1:8000/> en el navegador.

## Páginas

- `/` → lista de empleados
- `/nuevo/` → formulario para registrar un empleado
- `/tarjeta/<id>/` → tarjeta de identificación
- `/admin/` → administración de Django (opcional)

## Archivos importantes

- `empleados/models.py` → el modelo `Empleado` (lo que se guarda)
- `empleados/forms.py` → el formulario, creado a partir del modelo
- `empleados/views.py` → lista, crear y tarjeta
- `empleados/templates/empleados/` → las páginas HTML
- `empleados/static/empleados/estilos.css` → los estilos
