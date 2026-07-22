from django.urls import path
from . import views

urlpatterns = [
    path("", views.welcome, name="welcome"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("panel-cliente/", views.panel_cliente, name="panel_cliente"),
    path("panel-empleado/", views.panel_empleado, name="panel_empleado"),
    path("producto/<str:nombre>/", views.producto, name="producto"),
    path("catalogo/", views.catalogo, name="catalogo"),
    path("carrito/", views.carrito, name="carrito"),
    path("vision/", views.vision, name="vision"),
    path("laptop/", views.laptop, name="laptop"),
    path("telefono/", views.telefono, name="telefono"),
    path("consola/", views.consola, name="consola"),
    path("componente/", views.componente, name="componente"),
    path("gadget/", views.gadget, name="gadget"),
    path("accesorio/", views.accesorio, name="accesorio"),
    path("contacto/", views.contacto, name="contacto"),
    path("ofertas/", views.ofertas, name="ofertas"),
    path("novedades/", views.novedades, name="novedades"),
    path("gaming/", views.gaming, name="gaming"),
    
    # ==================== PANEL DE EMPLEADOS ====================
    path("panel/", views.panel_empleado_dashboard, name="panel_dashboard"),
    
    # Productos
    path("panel/productos/", views.producto_list, name="producto_list"),
    path("panel/productos/nuevo/", views.producto_create, name="producto_create"),
    path("panel/productos/<int:pk>/editar/", views.producto_update, name="producto_update"),
    path("panel/productos/<int:pk>/toggle-activo/", views.producto_toggle_activo, name="producto_toggle_activo"),

    # Categorías
    path("panel/categorias/", views.categoria_list, name="categoria_list"),
    path("panel/categorias/nuevo/", views.categoria_create, name="categoria_create"),
    path("panel/categorias/<int:pk>/editar/", views.categoria_update, name="categoria_update"),
    path("panel/categorias/<int:pk>/toggle-activo/", views.categoria_toggle_activo, name="categoria_toggle_activo"),
]
