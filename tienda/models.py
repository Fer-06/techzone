from django.contrib.auth.models import User
from django.db import models


class PerfilUsuario(models.Model):
    CARGO_CHOICES = (
        ("cliente", "Cliente"),
        ("empleado", "Empleado"),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="perfil")
    cargo = models.CharField(max_length=20, choices=CARGO_CHOICES)

    def __str__(self):
        return f"{self.user.username} ({self.cargo})"


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    precio = models.CharField(max_length=50)
    badge = models.CharField(max_length=50, blank=True, null=True)
    descripcion = models.TextField()
    imagen = models.CharField(max_length=200)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="productos")
    features = models.JSONField(default=list, blank=True)
    especificaciones = models.JSONField(default=list, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre
