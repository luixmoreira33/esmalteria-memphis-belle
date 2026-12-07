from django.contrib import admin
from .models import Cliente


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'whatsapp', 'email', 'ativo')
    search_fields = ('nome', 'whatsapp', 'email')
    list_filter = ('ativo',)
