from django.contrib import admin
from .models import CategoriaServico, Servico


@admin.register(CategoriaServico)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'slug', 'ordem', 'ativo')
    prepopulated_fields = {'slug': ('nome',)}


@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'categoria', 'preco', 'duracao_minutos', 'comissao_percentual', 'ativo', 'destaque', 'is_placeholder')
    list_filter = ('categoria', 'ativo', 'destaque', 'is_placeholder')
    search_fields = ('nome',)
    list_editable = ('comissao_percentual', 'preco', 'ativo')
