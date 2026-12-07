from django.db import models
from django.conf import settings


class Notificacao(models.Model):
    """Central de notificações - extensível para outros canais no futuro."""
    class Tipo(models.TextChoices):
        NOVO_AGENDAMENTO = 'novo_agendamento', 'Novo agendamento'
        REAGENDAMENTO = 'reagendamento', 'Reagendamento'
        CANCELAMENTO = 'cancelamento', 'Cancelamento'
        LISTA_ESPERA = 'lista_espera', 'Lista de espera'
        SEM_CHECKIN = 'sem_checkin', 'Sem check-in'
        NO_SHOW = 'no_show', 'Possível no-show'
        COMANDA_ABERTA = 'comanda_aberta', 'Comanda aberta'
        ESTOQUE_BAIXO = 'estoque_baixo', 'Estoque baixo'
        ANIVERSARIANTE = 'aniversariante', 'Aniversariante'
        FALHA_GOOGLE = 'falha_google', 'Falha Google Calendar'

    tipo = models.CharField(max_length=30, choices=Tipo.choices)
    titulo = models.CharField(max_length=200)
    mensagem = models.TextField()
    link = models.CharField(max_length=500, blank=True, help_text='URL ou objeto relacionado')
    destinatario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='notificacoes'
    )
    # Role-based: if destinatario is null, visible to role
    role_alvo = models.CharField(max_length=20, blank=True, help_text='gestor, recepcao, profissional')
    lida = models.BooleanField(default=False)
    data_leitura = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Notificação'
        verbose_name_plural = 'Notificações'
        ordering = ['-created_at']

    def __str__(self):
        return self.titulo
