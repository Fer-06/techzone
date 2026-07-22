from django import template

register = template.Library()

@register.filter
def can_access_panel(user):
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    try:
        return hasattr(user, 'perfil') and user.perfil.cargo == 'empleado'
    except:
        return False