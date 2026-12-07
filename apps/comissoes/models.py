from django.db import models


class Comissao(models.Model):
    """Comissão calculada por serviço executado."""
    item_comanda = models.OneToOneField('atendimentos.ItemComanda', on_delete=models.CASCADE, related_name='comissao')
    profissional = models.ForeignKey('profissionais.Profissional', on_delete=models.PROTECT)
    valor_base = models.DecimalField(max_digits=10, decimal_places=2)
    percentual = models.DecimalField(max_digits=5, decimal_places=2)
    valor_comissao = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=20,
        choices=[('a_pagar', 'A pagar'), ('pago', 'Pago'), ('cancelado', 'Cancelado')],
        default='a_pagar'
    )
    data_pagamento = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Comissão'
        verbose_name_plural = 'Comissões'

    def __str__(self):
        return f"{self.profissional} - R${self.valor_comissao}"
