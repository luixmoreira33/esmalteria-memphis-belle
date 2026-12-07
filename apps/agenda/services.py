"""
Integração Google Calendar.

Estratégia:
- 1 calendário geral da esmalteria (GOOGLE_CALENDAR_ID)
- 1 calendário por profissional (Profissional.google_calendar_id)

Eventos são criados/atualizados nos dois quando aplicável.
"""
import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from django.conf import settings


def get_calendar_service():
    creds_file = os.getenv('GOOGLE_CALENDAR_CREDENTIALS_FILE', 'google-credentials.json')
    if not os.path.exists(creds_file):
        return None
    credentials = service_account.Credentials.from_service_account_file(
        creds_file,
        scopes=['https://www.googleapis.com/auth/calendar']
    )
    return build('calendar', 'v3', credentials=credentials)


def sync_agendamento(agendamento):
    """
    Cria/atualiza evento no calendário geral e no calendário do profissional.
    Retorna o event_id principal.
    """
    service = get_calendar_service()
    if not service:
        return None

    # Montar título e descrição
    servicos_nomes = ', '.join(item.servico.nome for item in agendamento.itens.all())
    titulo = f"{servicos_nomes} – {agendamento.cliente.nome}"
    descricao = f"Telefone: {agendamento.cliente.whatsapp}\nOrigem: {agendamento.origem}"

    event_body = {
        'summary': titulo,
        'description': descricao,
        'start': {
            'dateTime': agendamento.data_hora_inicio.isoformat(),
            'timeZone': 'America/Sao_Paulo',
        },
        'end': {
            'dateTime': agendamento.data_hora_fim.isoformat(),
            'timeZone': 'America/Sao_Paulo',
        },
    }

    calendar_geral = os.getenv('GOOGLE_CALENDAR_ID', 'primary')

    # Calendário geral
    if agendamento.google_event_id:
        event = service.events().update(
            calendarId=calendar_geral,
            eventId=agendamento.google_event_id,
            body=event_body
        ).execute()
    else:
        event = service.events().insert(
            calendarId=calendar_geral,
            body=event_body
        ).execute()
        agendamento.google_event_id = event['id']
        agendamento.save(update_fields=['google_event_id'])

    # Calendário do profissional (se existir)
    if agendamento.profissional and agendamento.profissional.google_calendar_id:
        service.events().insert(
            calendarId=agendamento.profissional.google_calendar_id,
            body=event_body
        ).execute()

    return event.get('id')
