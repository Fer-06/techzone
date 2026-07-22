from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tienda.models import PerfilUsuario

class Command(BaseCommand):
    help = 'Crea un usuario de prueba con rol de empleado'

    def handle(self, *args, **kwargs):
        # Datos del usuario de prueba
        username = 'empleado'
        email = 'empleado@techzone.com'
        password = 'empleado123'
        
        # Verificamos si el usuario ya existe
        if User.objects.filter(username=username).exists():
            user = User.objects.get(username=username)
            self.stdout.write(self.style.WARNING(f'El usuario "{username}" ya existe!'))
        else:
            # Creamos el usuario
            user = User.objects.create_user(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f'Usuario "{username}" creado exitosamente!'))
        
        # Verificamos si el perfil existe
        if not hasattr(user, 'perfil'):
            PerfilUsuario.objects.create(user=user, cargo='empleado')
            self.stdout.write(self.style.SUCCESS(f'Perfil de empleado asignado a "{username}"!'))
        else:
            self.stdout.write(self.style.WARNING(f'El usuario "{username}" ya tiene un perfil!'))
        
        self.stdout.write(self.style.SUCCESS(f'\nCredenciales de acceso:'))
        self.stdout.write(f'  Usuario: {username}')
        self.stdout.write(f'  Contraseña: {password}')
