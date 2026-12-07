"""Serviço de cálculo de comissão."""
from decimal import Decimal
from apps.comissoes.models import Comissao
from apps.atendimentos.models import ItemComanda


def calcular_comissao(item: ItemComanda) -> Comissao:
    """
    Calcula e cria/atualiza a comissão de um item de comanda.
    Prioridade do percentual: Serviço > Profissional > 40%
    Base: líquido ou bruto conforme configuração do profissional.
    """
    profissional = item.profissional
    servico = item.servico

    percentual = profissional.get_comissao_percentual(servico)

    if profissional.comissao_sobre_liquido:
        valor_base = item.valor_liquido
    else:
        valor_base = item.valor

    valor_comissao = (valor_base * percentual / Decimal('100')).quantize(Decimal('0.01'))

    comissao, created = Comissao.objects.update_or_create(
        item_comanda=item,
        defaults={
            'profissional': profissional,
            'valor_base': valor_base,
            'percentual': percentual,
            'valor_comissao': valor_comissao,
        }
    )
    return comissao
