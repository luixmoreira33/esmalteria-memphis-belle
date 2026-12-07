from django.db import models
from django.conf import settings
from django.utils import timezone


class StatusAgendamento(models.TextChoices):
    AGENDADO = 'agendado', 'Agendado'
    CONFIRMADO = 'confirmado', 'Confirmado'
    CHECKIN = 'checkin', 'Check-in feito'
    EM_ATENDIMENTO = 'em_atendimento', 'Em atendimento'
    FINALIZADO = 'finalizado', 'Finalizado'
    CANCELADO = 'cancelado', 'Cancelado'
    FALTOU = 'faltou', 'Faltou'


class Agendamento(models.Model):
    cliente = models.ForeignKey('clientes.Cliente', on_delete=models.PROTECT, related_name='agendamentos')
    profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='agendamentos',
        help_text='Pode ser "qualquer disponível"'
    )
    data_hora_inicio = models.DateTimeField()
    data_hora_fim = models.DateTimeField()
    status = models.CharField(max_length=20, choices=StatusAgendamento.choices, default=StatusAgendamento.AGENDADO)
    observacoes = models.TextField(blank=True)
    origem = models.CharField(max_length=20, default='site', choices=[('site', 'Site'), ('painel', 'Painel'), ('walkin', 'Walk-in')])
    google_event_id = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'
        ordering = ['data_hora_inicio']

    def __str__(self):
        return f"{self.cliente.nome} - {self.data_hora_inicio.strftime('%d/%m %H:%M')}"

    @property
    def duracao_total(self):
        return self.data_hora_fim - self.data_hora_inicio


class ItemAgendamento(models.Model):
    """Serviços escolhidos no agendamento."""
    agendamento = models.ForeignKey(Agendamento, on_delete=models.CASCADE, related_name='itens')
    servico = models.ForeignKey('catalogo.Servico', on_delete=models.PROTECT)
    preco_no_momento = models.DecimalField(max_digits=10, decimal_places=2)
    duracao_minutos = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.servico.nome} - {self.agendamento}"
