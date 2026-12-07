from django.contrib import admin
from .models import Comanda, ItemComanda


class ItemComandaInline(admin.TabularInline):
    model = ItemComanda
    extra = 0


@admin.register(Comanda)
class ComandaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'status', 'data_atendimento')
    list_filter = ('status',)
    inlines = [ItemComandaInline]
