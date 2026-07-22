# TechZone - Django

Proyecto migrado desde Laravel (Blade + rutas) a Django.

## Cómo correrlo

```bash
pip install django
python manage.py migrate
python manage.py runserver
```

Abrir http://127.0.0.1:8000/

## Estructura
- `tienda/` — app Django (equivalente a las rutas/vistas de Laravel)
- `tienda/templates/tienda/` — plantillas (convertidas desde resources/views)
- `tienda/static/img/` — imágenes (desde public/img)
- `tienda/views.py` — vistas (antes: closures en routes/web.php)
- `tienda/urls.py` — rutas con los mismos nombres que en Laravel (route('x') → {% url 'x' %})

## Notas de la migración
- El login/registro de `contacto.blade.php` era solo JavaScript de cliente (no backend real en Laravel), se mantuvo igual.
- Los productos del buscador siguen hardcodeados en JS (igual que en el original).
- No había modelos ni controladores personalizados que migrar — el proyecto original era mayormente presentacional.
