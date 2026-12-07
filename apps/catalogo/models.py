from django.db import models


class CategoriaServico(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    ordem = models.PositiveIntegerField(default=0)
    ativo = models.BooleanField(default=True)
    icone = models.CharField(max_length=50, blank=True, help_text='Nome do ícone ou classe')

    class Meta:
        verbose_name = 'Categoria de Serviço'
        verbose_name_plural = 'Categorias de Serviços'
        ordering = ['ordem', 'nome']

    def __str__(self):
        return self.nome


class Servico(models.Model):
    categoria = models.ForeignKey(CategoriaServico, on_delete=models.PROTECT, related_name='servicos')
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    duracao_minutos = models.PositiveIntegerField(default=30)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    # Comissão padrão do serviço (pode ser sobrescrita por profissional)
    comissao_percentual = models.DecimalField(
        max_digits=5, decimal_places=2, default=40.00,
        help_text='% de comissão padrão deste serviço'
    )
    ativo = models.BooleanField(default=True)
    destaque = models.BooleanField(default=False)
    is_placeholder = models.BooleanField(default=False, help_text='Marcado como exemplo - ajustar valores')

    class Meta:
        verbose_name = 'Serviço'
        verbose_name_plural = 'Serviços'
        ordering = ['categoria__ordem', 'nome']

    def __str__(self):
        return f"{self.nome} ({self.duracao_minutos}min - R${self.preco})"
