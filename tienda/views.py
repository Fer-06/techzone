from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator

from .models import PerfilUsuario, Producto, Categoria
from .decorators import empleado_required
from .forms import ProductoForm, CategoriaForm


def welcome(request):
    if request.user.is_authenticated:
        return render(request, "tienda/welcome.html")
    return render(request, "tienda/login.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.POST.get("next") or request.GET.get("next") or "welcome"
            return redirect(next_url)
        return render(request, "tienda/login.html", {"error": "Credenciales inválidas"})

    return render(request, "tienda/login.html", {"next": request.GET.get("next")})


@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


@login_required
def panel_cliente(request):
    return render(request, "tienda/panel_cliente.html")


@login_required
def panel_empleado(request):
    if hasattr(request.user, 'perfil') and request.user.perfil.cargo == 'empleado':
        return redirect('panel_dashboard')
    return redirect('welcome')


@login_required
def producto(request, nombre):
    producto = get_object_or_404(Producto, slug=nombre, activo=True)
    return render(request, "tienda/producto.html", {"producto": producto, "slug": nombre})


@login_required
def catalogo(request):
    productos = Producto.objects.filter(activo=True)
    return render(request, "tienda/catalogo.html", {"productos": productos})

@login_required
def carrito(request):
    return render(request, "tienda/carrito.html")

@login_required
def vision(request):
    return render(request, "tienda/vision.html")

@login_required
def laptop(request):
    categoria = Categoria.objects.filter(nombre="Laptop", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/laptop.html", {"productos": productos})

@login_required
def telefono(request):
    categoria = Categoria.objects.filter(nombre="Teléfono", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/telefono.html", {"productos": productos})

@login_required
def consola(request):
    categoria = Categoria.objects.filter(nombre="Consola", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/consola.html", {"productos": productos})

@login_required
def componente(request):
    categoria = Categoria.objects.filter(nombre__iexact="Componente", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/componente.html", {"productos": productos})

@login_required
def gadget(request):
    categoria = Categoria.objects.filter(nombre__iexact="Gadget", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/gadget.html", {"productos": productos})

@login_required
def accesorio(request):
    categoria = Categoria.objects.filter(nombre__iexact="Hogar", activo=True).first()
    if not categoria:
        categoria = Categoria.objects.filter(nombre__iexact="Accesorio", activo=True).first()
    productos = Producto.objects.filter(categoria=categoria, activo=True) if categoria else []
    return render(request, "tienda/accesorio.html", {"productos": productos})

@login_required
def contacto(request):
    return render(request, "tienda/contacto.html")

@login_required
def ofertas(request):
    return render(request, "tienda/ofertas.html")

@login_required
def novedades(request):
    return render(request, "tienda/novedades.html")

@login_required
def gaming(request):
    return render(request, "tienda/gaming.html")


# ==================== PANEL DE EMPLEADOS ====================
@empleado_required
def panel_empleado_dashboard(request):
    total_productos = Producto.objects.count()
    total_categorias = Categoria.objects.count()
    productos_recientes = Producto.objects.order_by('-fecha_creacion')[:5]
    return render(request, 'tienda/panel/dashboard.html', {
        'total_productos': total_productos,
        'total_categorias': total_categorias,
        'productos_recientes': productos_recientes
    })


# ==================== PRODUCTOS ====================
@empleado_required
def producto_list(request):
    productos_list = Producto.objects.select_related('categoria').all()
    per_page = request.GET.get('per_page', 10)
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 10
    except (ValueError, TypeError):
        per_page = 10
    paginator = Paginator(productos_list, per_page)
    page_number = request.GET.get('page', 1)
    productos = paginator.get_page(page_number)
    return render(request, 'tienda/panel/producto_list.html', {'productos': productos, 'per_page': per_page})


@empleado_required
def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, user=request.user)
        if form.is_valid():
            producto = form.save(commit=False)
            # Convert features and especificaciones from text to lists
            if 'features' in form.cleaned_data and form.cleaned_data['features']:
                producto.features = [line.strip() for line in form.cleaned_data['features'].split('\n') if line.strip()]
            if 'especificaciones' in form.cleaned_data and form.cleaned_data['especificaciones']:
                producto.especificaciones = [line.strip() for line in form.cleaned_data['especificaciones'].split('\n') if line.strip()]
            producto.save()
            messages.success(request, 'Producto creado correctamente.')
            return redirect('producto_list')
    else:
        form = ProductoForm(user=request.user)
    return render(request, 'tienda/panel/producto_form.html', {'form': form, 'titulo': 'Nuevo Producto'})


@empleado_required
def producto_update(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto, user=request.user)
        if form.is_valid():
            producto = form.save(commit=False)
            if 'features' in form.cleaned_data and form.cleaned_data['features']:
                producto.features = [line.strip() for line in form.cleaned_data['features'].split('\n') if line.strip()]
            if 'especificaciones' in form.cleaned_data and form.cleaned_data['especificaciones']:
                producto.especificaciones = [line.strip() for line in form.cleaned_data['especificaciones'].split('\n') if line.strip()]
            producto.save()
            messages.success(request, 'Producto actualizado correctamente.')
            return redirect('producto_list')
    else:
        # Convert lists to text for the form
        initial = {}
        if producto.features:
            initial['features'] = '\n'.join(producto.features)
        if producto.especificaciones:
            initial['especificaciones'] = '\n'.join(producto.especificaciones)
        form = ProductoForm(instance=producto, initial=initial, user=request.user)
    return render(request, 'tienda/panel/producto_form.html', {'form': form, 'titulo': 'Editar Producto'})


@empleado_required
def producto_toggle_activo(request, pk):
    # Only superusers can toggle active status
    if not request.user.is_superuser:
        messages.error(request, 'No tienes permiso para modificar el estado de los productos.')
        return redirect('producto_list')
    
    producto = get_object_or_404(Producto, pk=pk)
    producto.activo = not producto.activo
    producto.save()
    if producto.activo:
        messages.success(request, 'Producto activado correctamente.')
    else:
        messages.success(request, 'Producto desactivado correctamente.')
    return redirect('producto_list')


# ==================== CATEGORÍAS ====================
@empleado_required
def categoria_list(request):
    categorias_list = Categoria.objects.prefetch_related('productos').all()
    per_page = request.GET.get('per_page', 10)
    try:
        per_page = int(per_page)
        if per_page not in [5, 10, 20]:
            per_page = 10
    except (ValueError, TypeError):
        per_page = 10
    paginator = Paginator(categorias_list, per_page)
    page_number = request.GET.get('page', 1)
    categorias = paginator.get_page(page_number)
    return render(request, 'tienda/panel/categoria_list.html', {'categorias': categorias, 'per_page': per_page})


@empleado_required
def categoria_create(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría creada correctamente.')
            return redirect('categoria_list')
    else:
        form = CategoriaForm(user=request.user)
    return render(request, 'tienda/panel/categoria_form.html', {'form': form, 'titulo': 'Nueva Categoría'})


@empleado_required
def categoria_update(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Categoría actualizada correctamente.')
            return redirect('categoria_list')
    else:
        form = CategoriaForm(instance=categoria, user=request.user)
    return render(request, 'tienda/panel/categoria_form.html', {'form': form, 'titulo': 'Editar Categoría'})


@empleado_required
def categoria_toggle_activo(request, pk):
    # Only superusers can toggle active status
    if not request.user.is_superuser:
        messages.error(request, 'No tienes permiso para modificar el estado de las categorías.')
        return redirect('categoria_list')
    
    categoria = get_object_or_404(Categoria, pk=pk)
    categoria.activo = not categoria.activo
    categoria.save()
    if categoria.activo:
        messages.success(request, 'Categoría activada correctamente.')
    else:
        messages.success(request, 'Categoría desactivada correctamente.')
    return redirect('categoria_list')

