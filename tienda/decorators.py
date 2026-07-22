from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from functools import wraps


def empleado_required(view_func):
    @wraps(view_func)
    @login_required
    def _wrapped_view(request, *args, **kwargs):
        user = request.user
        # Superusuario siempre puede acceder
        if user.is_superuser:
            return view_func(request, *args, **kwargs)
        # Verificar si el usuario tiene perfil
        if not hasattr(user, 'perfil'):
            messages.error(request, 'No tienes permiso para acceder a esta sección.')
            return redirect('welcome')
        # Verificar si el cargo es empleado
        if user.perfil.cargo != 'empleado':
            messages.error(request, 'No tienes permiso para acceder a esta sección.')
            return redirect('welcome')
        # Todo ok, mostrar la vista
        return view_func(request, *args, **kwargs)
    return _wrapped_view
