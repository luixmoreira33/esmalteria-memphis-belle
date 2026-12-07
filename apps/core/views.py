from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.catalogo.models import Servico, CategoriaServico
from apps.agenda.models import Agendamento
from apps.atendimentos.models import Comanda
from django.utils import timezone


def home(request):
    categorias = CategoriaServico.objects.filter(ativo=True).prefetch_related('servicos')
    destaques = Servico.objects.filter(destaque=True, ativo=True)[:6]
    return render(request, 'public/home.html', {
        'categorias': categorias,
        'destaques': destaques,
    })


def servicos(request):
    categorias = CategoriaServico.objects.filter(ativo=True).prefetch_related('servicos')
    return render(request, 'public/servicos.html', {'categorias': categorias})


def agendar(request):
    servicos = Servico.objects.filter(ativo=True).select_related('categoria')
    return render(request, 'public/agendar.html', {'servicos': servicos})


@login_required
def dashboard(request):
    hoje = timezone.now().date()
    agendamentos_hoje = Agendamento.objects.filter(
        data_hora_inicio__date=hoje
    ).select_related('cliente', 'profissional')
    comandas_abertas = Comanda.objects.filter(status='aberta')
    return render(request, 'painel/dashboard.html', {
        'agendamentos_hoje': agendamentos_hoje,
        'comandas_abertas': comandas_abertas,
    })


@login_required
def agenda_view(request):
    return render(request, 'painel/agenda.html')
