from django.db import models
from django.conf import settings


class Cliente(models.Model):
    """CRM do cliente - pode ser vinculado a User ou convidado."""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cliente_profile'
    )
    nome = models.CharField(max_length=200)
    whatsapp = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    aniversario = models.DateField(null=True, blank=True)
    observacoes = models.TextField(blank=True, help_text='Preferências, alergias, anamnese')
    alergias = models.TextField(blank=True)
    consentimento_lgpd = models.BooleanField(default=False)
    ativo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['nome']

    def __str__(self):
        return self.nome
