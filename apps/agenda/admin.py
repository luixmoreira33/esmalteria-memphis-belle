from django.contrib import admin
from .models import Agendamento, ItemAgendamento


class ItemAgendamentoInline(admin.TabularInline):
    model = ItemAgendamento
    extra = 1


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'data_hora_inicio', 'status', 'profissional', 'origem')
    list_filter = ('status', 'origem')
    inlines = [ItemAgendamentoInline]
    date_hierarchy = 'data_hora_inicio'
