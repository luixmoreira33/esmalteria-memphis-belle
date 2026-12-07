from django.db import models
from django.conf import settings


class Profissional(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profissional_profile'
    )
    nome_exibicao = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    foto = models.ImageField(upload_to='profissionais/', null=True, blank=True)
    especialidades = models.ManyToManyField('catalogo.Servico', blank=True, related_name='profissionais_habilitados')
    # Comissão padrão do profissional (fallback se serviço não tiver)
    comissao_percentual = models.DecimalField(max_digits=5, decimal_places=2, default=40.00, help_text='% padrão do profissional')
    comissao_sobre_liquido = models.BooleanField(default=True, help_text='Incide sobre valor após desconto')
    # Google Calendar individual
    google_calendar_id = models.CharField(max_length=255, blank=True, help_text='ID do calendário individual do profissional')
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Profissional'
        verbose_name_plural = 'Profissionais'

    def __str__(self):
        return self.nome_exibicao

    def get_comissao_percentual(self, servico):
        """Prioridade: serviço > profissional > 40%"""
        if servico and servico.comissao_percentual is not None:
            return servico.comissao_percentual
        return self.comissao_percentual
