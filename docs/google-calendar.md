# Google Calendar - Configuração Final

## Arquitetura
- **1 calendário geral** da esmalteria (`GOOGLE_CALENDAR_ID`)
- **1 calendário por profissional** (`Profissional.google_calendar_id`)

Ambos recebem o evento do agendamento.

## Passos
1. Crie o calendário geral no Google Calendar da conta da esmalteria.
2. Crie um calendário por profissional (ou use os existentes).
3. Crie uma **Conta de Serviço** no Google Cloud.
4. Compartilhe todos os calendários com o e-mail da conta de serviço (permissão de editor).
5. Baixe o JSON e coloque como `google-credentials.json` na raiz.
6. Preencha no `.env`:
   ```
   GOOGLE_CALENDAR_CREDENTIALS_FILE=google-credentials.json
   GOOGLE_CALENDAR_ID=seu-id-do-calendario-geral
   ```
7. No Admin, preencha o campo `google_calendar_id` de cada profissional.

## Código
Ver `apps/agenda/services.py` → `sync_agendamento()`.
