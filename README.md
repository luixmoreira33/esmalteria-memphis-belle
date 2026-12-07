# Esmalteria Memphis Belle

Sistema web completo para gestão de esmalteria: site público com agendamento online + painel interno (check-in, comanda, comissões, agenda, notificações).

## Stack
- Django 5.x + Templates + HTMX + Alpine.js
- Tailwind CSS
- PostgreSQL + Redis + Celery
- Google Calendar integration

## Identidade Visual
- Logo horizontal e vertical em `static/logo/`
- Paleta: bordo `#8B1E2D`, dourado, off-white
- Tipografia: Great Vibes (destaques) + Inter

## Como rodar (Docker)

```bash
cp .env.example .env
# Edite .env se necessário
docker-compose up --build
```

Acesse: http://localhost:8000

### Seed de dados
```bash
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py seed
```

- Superusuário: `admin` / `admin123`
- Profissionais: `prof1`, `prof2`, `prof3` / `prof123`

## Desenvolvimento local (sem Docker)
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Use SQLite: export USE_SQLITE=True
python manage.py migrate
python manage.py seed
python manage.py runserver
```

## Google Calendar
1. Crie projeto no Google Cloud Console
2. Ative Calendar API
3. Crie credenciais OAuth2 ou conta de serviço
4. Baixe `google-credentials.json` ou `client_secrets.json`
5. Configure no painel (em breve) ou via settings

## Roadmap
- **MVP**: Site + Agendamento + Google Calendar + Check-in/Comanda/Comissão + Agenda + Notificações
- Depois: Financeiro, Estoque, CRM avançado, Marketing

## Manual rápido
- **Gestor**: Acesso total via `/admin/` e painel
- **Recepção**: Agenda, check-in, comanda
- **Profissional**: Própria agenda e comissões
- **Cliente**: Agendamento pelo site

Serviços e preços no seed são **PLACEHOLDERS** — ajuste no admin ou painel.