# Arquitetura - Esmalteria Memphis Belle

## Apps
- `accounts`: Custom User + roles
- `clientes`: CRM
- `catalogo`: Categorias e Serviços
- `profissionais`: Perfil, especialidades, comissão
- `agenda`: Agendamento + itens + status
- `atendimentos`: Comanda + itens executados (com histórico)
- `comissoes`: Cálculo automático
- `notificacoes`: Central + signals
- `financeiro`, `estoque`, `marketing`, `relatorios`, `core`

## Fluxos críticos
1. Agendamento público (HTMX multi-step) → cria Agendamento + itens → sync Google Calendar
2. Check-in → cria/atualiza Comanda → vincula profissional real
3. Fechamento → calcula comissões → notificações
4. Notificações: signals + Celery tasks (no-show, aniversariantes, estoque)

## Próximos passos de implementação
- Disponibilidade de horários (considerando escala, bloqueios, recursos)
- FullCalendar no painel
- Central de notificações com HTMX polling 15s + Alpine toast
- Cálculo de comissão no fechamento
- Testes pytest
