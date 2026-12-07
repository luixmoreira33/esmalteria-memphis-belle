from django.db import models
from simple_history.models import HistoricalRecords


class Comanda(models.Model):
    """Comanda / Atendimento - núcleo do sistema."""
    agendamento = models.OneToOneField(
        'agenda.Agendamento',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='comanda'
    )
    cliente = models.ForeignKey('clientes.Cliente', on_delete=models.PROTECT, related_name='comandas')
    data_atendimento = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ('aberta', 'Aberta'),
            ('em_atendimento', 'Em atendimento'),
            ('finalizada', 'Finalizada'),
            ('cancelada', 'Cancelada'),
        ],
        default='aberta'
    )
    observacoes = models.TextField(blank=True)
    desconto_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gorjeta = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    gorjeta_profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='gorjetas'
    )
    history = HistoricalRecords()

    class Meta:
        verbose_name = 'Comanda'
        verbose_name_plural = 'Comandas'

    def __str__(self):
        return f"Comanda #{self.id} - {self.cliente.nome}"

    @property
    def valor_bruto(self):
        return sum(item.valor for item in self.itens.all())

    @property
    def valor_liquido(self):
        return self.valor_bruto - self.desconto_total


class ItemComanda(models.Model):
    """Serviço executado na comanda (pode ser diferente do agendado)."""
    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE, related_name='itens')
    servico = models.ForeignKey('catalogo.Servico', on_delete=models.PROTECT)
    profissional = models.ForeignKey('profissionais.Profissional', on_delete=models.PROTECT)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    desconto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    observacao = models.CharField(max_length=255, blank=True)
    history = HistoricalRecords()

    def __str__(self):
        return f"{self.servico.nome} por {self.profissional.nome_exibicao}"

    @property
    def valor_liquido(self):
        return self.valor - self.desconto
