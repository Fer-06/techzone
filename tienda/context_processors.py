from .models import Producto


def productos_context(request):
    productos = Producto.objects.filter(activo=True).values(
        "nombre",
        "slug",
        "precio",
        "badge",
        "descripcion",
        "imagen"
    )
    return {
        "productos_data": list(productos),
    }
