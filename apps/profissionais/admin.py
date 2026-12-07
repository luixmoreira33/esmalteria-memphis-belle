from django.contrib import admin
from .models import Profissional


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = ('nome_exibicao', 'user', 'comissao_percentual', 'google_calendar_id', 'ativo')
    filter_horizontal = ('especialidades',)
    search_fields = ('nome_exibicao',)
