from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import PerfilUsuario


class LoginYRolesTests(TestCase):
    def test_la_pagina_principal_muestra_login_si_no_hay_sesion(self):
        response = self.client.get(reverse("welcome"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Iniciar sesión")
        self.assertContains(response, f'action="{reverse("login")}"')

    def test_el_catalogo_requiere_login(self):
        response = self.client.get(reverse("catalogo"))

        self.assertRedirects(response, f"{reverse('login')}?next={reverse('catalogo')}")

    def test_login_cliente_redirige_al_home(self):
        user = User.objects.create_user(username="cliente1", password="abc12345")
        PerfilUsuario.objects.create(user=user, cargo="cliente")

        response = self.client.post(
            reverse("login"),
            {"username": "cliente1", "password": "abc12345"},
            follow=False,
        )

        self.assertRedirects(response, reverse("welcome"))

    def test_login_empleado_redirige_al_home(self):
        user = User.objects.create_user(username="empleado1", password="abc12345")
        PerfilUsuario.objects.create(user=user, cargo="empleado")

        response = self.client.post(
            reverse("login"),
            {"username": "empleado1", "password": "abc12345"},
            follow=False,
        )

        self.assertRedirects(response, reverse("welcome"))
