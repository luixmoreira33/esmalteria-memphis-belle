from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.catalogo.models import CategoriaServico, Servico
from apps.profissionais.models import Profissional
from apps.clientes.models import Cliente

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed initial data for Memphis Belle (placeholders)'

    def handle(self, *args, **options):
        self.stdout.write('Seeding Memphis Belle...')

        # Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin',
                email='admin@esmalteriamemphis.com.br',
                password='admin123',
                role=User.Role.GESTOR,
                first_name='Admin',
                last_name='Memphis'
            )
            self.stdout.write(self.style.SUCCESS('Superuser created: admin / admin123'))

        # Categories
        categorias_data = [
            ('Podologia', 'podologia', 1),
            ('Unhas / Manicure / Pedicure', 'unhas', 2),
            ('Massagem', 'massagem', 3),
            ('Limpeza de Pele', 'limpeza-pele', 4),
            ('Cílios', 'cilios', 5),
            ('Sobrancelhas', 'sobrancelhas', 6),
            ('Cabelo', 'cabelo', 7),
            ('Depilação', 'depilacao', 8),
            ('Outros', 'outros', 9),
        ]
        categorias = {}
        for nome, slug, ordem in categorias_data:
            cat, created = CategoriaServico.objects.get_or_create(
                slug=slug,
                defaults={'nome': nome, 'ordem': ordem}
            )
            categorias[slug] = cat
            if created:
                self.stdout.write(f'Categoria: {nome}')

        # Services (PLACEHOLDERS - owner will adjust prices and commissions)
        servicos_data = [
            ('unhas', 'Manicure simples', 45, 35.00, 40.00, True),
            ('unhas', 'Pedicure simples', 60, 45.00, 40.00, True),
            ('unhas', 'Mão + Pé', 90, 75.00, 40.00, True),
            ('unhas', 'Esmaltação em gel', 60, 55.00, 35.00, False),
            ('podologia', 'Podologia básica', 60, 80.00, 30.00, True),
            ('cilios', 'Extensão de cílios', 120, 150.00, 40.00, False),
            ('sobrancelhas', 'Design de sobrancelhas', 30, 40.00, 40.00, False),
            ('massagem', 'Massagem relaxante', 60, 90.00, 35.00, False),
        ]
        for cat_slug, nome, duracao, preco, comissao, destaque in servicos_data:
            Servico.objects.get_or_create(
                nome=nome,
                categoria=categorias[cat_slug],
                defaults={
                    'duracao_minutos': duracao,
                    'preco': preco,
                    'comissao_percentual': comissao,
                    'destaque': destaque,
                    'is_placeholder': True,
                    'descricao': 'Serviço de exemplo - ajustar preço, comissão e descrição no painel.'
                }
            )

        # Professionals (fictitious)
        for i, nome in enumerate(['Ana Clara', 'Beatriz', 'Camila'], 1):
            username = f'prof{i}'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    password='prof123',
                    first_name=nome.split()[0],
                    last_name=nome.split()[-1] if ' ' in nome else '',
                    role=User.Role.PROFISSIONAL,
                    phone='1199999000' + str(i)
                )
                Profissional.objects.create(
                    user=user,
                    nome_exibicao=nome,
                    bio=f'Profissional especializada em unhas e cuidados. Exemplo {i}.',
                    comissao_percentual=40.00
                )
                self.stdout.write(f'Profissional: {nome}')

        # Sample client
        if not Cliente.objects.filter(whatsapp='11988887777').exists():
            Cliente.objects.create(
                nome='Cliente Exemplo',
                whatsapp='11988887777',
                email='cliente@example.com',
                consentimento_lgpd=True
            )

        self.stdout.write(self.style.SUCCESS('Seed completed successfully!'))
        self.stdout.write('Login: admin / admin123')
        self.stdout.write('Profissionais: prof1, prof2, prof3 / prof123')
