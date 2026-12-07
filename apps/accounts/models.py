from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom User with roles for Memphis Belle."""
    class Role(models.TextChoices):
        CLIENTE = 'cliente', 'Cliente'
        GESTOR = 'gestor', 'Gestor/Administrador'
        RECEPCAO = 'recepcao', 'Recepção'
        PROFISSIONAL = 'profissional', 'Profissional'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CLIENTE,
    )
    phone = models.CharField(max_length=20, blank=True, verbose_name='WhatsApp')
    birth_date = models.DateField(null=True, blank=True, verbose_name='Aniversário')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def is_gestor(self):
        return self.role == self.Role.GESTOR or self.is_superuser

    def is_recepcao(self):
        return self.role in [self.Role.GESTOR, self.Role.RECEPCAO] or self.is_superuser

    def is_profissional(self):
        return self.role == self.Role.PROFISSIONAL

    def is_cliente(self):
        return self.role == self.Role.CLIENTE

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
