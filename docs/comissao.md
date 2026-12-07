# Regras de Comissão - Esmalteria Memphis Belle

## Prioridade do percentual
1. **Serviço** (`Servico.comissao_percentual`) — valor principal
2. **Profissional** (`Profissional.comissao_percentual`) — fallback
3. **40%** — padrão do sistema

## Base de cálculo
- Configurável por profissional: `comissao_sobre_liquido` (True = após desconto)
- Calculado automaticamente no fechamento da comanda via `apps.comissoes.services.calcular_comissao`

## Quando você informar os %
Basta editar no Admin Django ou no painel (quando pronto):
- Em cada **Serviço** → campo "Comissão percentual"
- Opcionalmente ajustar por profissional

Os valores do seed são placeholders (40%).
