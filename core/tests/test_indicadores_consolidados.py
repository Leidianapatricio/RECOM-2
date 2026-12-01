from datetime import time, timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from escolas.models import Escola, EscolaProblematica, TipoProblematica
from usuarios.models import Usuario
from visitas.models import RondaVisita


pytestmark = pytest.mark.django_db


@pytest.fixture
def usuario_coordenador(django_user_model):
    conta = django_user_model.objects.create_user(
        username="coordenador-t70",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome="Coordenador T70",
        matricula="T70-COORD",
        perfil="COORDENADOR",
        primeiro_acesso=False,
    )
    return conta


@pytest.fixture
def cliente_coordenador(client, usuario_coordenador):
    client.force_login(usuario_coordenador)
    return client


def criar_escola(nome, polo, *, ativa=True, bairro="Centro"):
    return Escola.objects.create(
        nome=nome,
        polo=polo,
        endereco=f"Rua {nome}, 10",
        bairro=bairro,
        ativa=ativa,
    )


def criar_visita(escola, equipe, data):
    return RondaVisita.objects.create(
        escola=escola,
        equipe=equipe,
        data_visita=data,
        horario=time(8, 0),
    )


def test_t70_indicadores_e_graficos_correspondem_aos_registros(
    cliente_coordenador,
):
    hoje = timezone.localdate()
    escola_a = criar_escola("T70 Horizonte", 1)
    escola_b = criar_escola("T70 Aurora", 2, bairro="Bancários")
    criar_escola("T70 Sem visitas", 3)
    escola_inativa = criar_escola("T70 Inativa", 4, ativa=False)

    criar_visita(escola_a, "A", hoje)
    criar_visita(escola_a, "B", hoje - timedelta(days=1))
    criar_visita(escola_b, "A", hoje)
    criar_visita(escola_inativa, "C", hoje)

    vandalismo = TipoProblematica.objects.create(nome="T70 Vandalismo")
    iluminacao = TipoProblematica.objects.create(nome="T70 Iluminação")
    furto = TipoProblematica.objects.create(nome="T70 Furto")
    EscolaProblematica.objects.create(
        escola=escola_a,
        tipo_problematica=vandalismo,
    )
    EscolaProblematica.objects.create(
        escola=escola_b,
        tipo_problematica=vandalismo,
        situacao="EM_ACOMPANHAMENTO",
    )
    EscolaProblematica.objects.create(
        escola=escola_a,
        tipo_problematica=iluminacao,
        situacao="RESOLVIDA",
    )
    EscolaProblematica.objects.create(
        escola=escola_inativa,
        tipo_problematica=furto,
    )

    response = cliente_coordenador.get(
        reverse("core:dashboard_coordenador"),
        {"periodo": "todos"},
    )

    assert response.status_code == 200
    assert response.context["total_escolas"] == 4
    assert response.context["escolas_ativas"] == 3
    assert response.context["total_visitas"] == 4
    assert response.context["escolas_visitadas"] == 2
    assert response.context["escolas_nao_visitadas"] == 1
    assert response.context["percentual_cobertura"] == 66.7
    assert response.context["total_problematicas"] == 4

    categorias = response.context["problematicas_por_tipo"]
    assert categorias == [
        {"tipo_problematica__nome": "T70 Vandalismo", "total": 2},
        {"tipo_problematica__nome": "T70 Furto", "total": 1},
        {"tipo_problematica__nome": "T70 Iluminação", "total": 1},
    ]
    grafico_categorias = response.context["dados_graficos"][
        "problematicas_por_tipo"
    ]
    assert grafico_categorias["labels"] == [
        item["tipo_problematica__nome"] for item in categorias
    ]
    assert grafico_categorias["valores"] == [item["total"] for item in categorias]
    assert sum(grafico_categorias["valores"]) == response.context[
        "total_problematicas"
    ]
    assert sum(
        item["total"]
        for item in response.context["visitas_por_equipe"]
    ) == response.context["total_visitas"]


def test_t70_periodo_personalizado_filtra_visitas_e_cobertura(
    cliente_coordenador,
):
    hoje = timezone.localdate()
    escola_a = criar_escola("T70 Período A", 1)
    escola_b = criar_escola("T70 Período B", 2)
    criar_visita(escola_a, "A", hoje)
    criar_visita(escola_a, "B", hoje - timedelta(days=1))
    criar_visita(escola_b, "C", hoje - timedelta(days=2))

    response = cliente_coordenador.get(
        reverse("core:dashboard_coordenador"),
        {
            "periodo": "personalizado",
            "data_inicio": hoje.isoformat(),
            "data_fim": hoje.isoformat(),
        },
    )

    assert response.status_code == 200
    assert response.context["total_visitas"] == 1
    assert response.context["escolas_visitadas"] == 1
    assert response.context["visitas_por_equipe"] == [
        {"equipe": nome, "total": 1 if codigo == "A" else 0}
        for codigo, nome in RondaVisita.EQUIPE_CHOICES
    ]
    assert response.context["dados_graficos"]["cobertura_escolar"][
        "valores"
    ] == [1, 1]


def test_t70_sem_registros_apresenta_zeros_e_graficos_consistentes(
    cliente_coordenador,
):
    response = cliente_coordenador.get(
        reverse("core:dashboard_coordenador"),
        {"periodo": "todos"},
    )

    assert response.status_code == 200
    assert response.context["total_escolas"] == 0
    assert response.context["total_visitas"] == 0
    assert response.context["total_problematicas"] == 0
    assert response.context["escolas_visitadas"] == 0
    assert response.context["percentual_cobertura"] == 0
    assert response.context["dados_graficos"]["cobertura_escolar"][
        "valores"
    ] == [0, 0]
    assert response.context["dados_graficos"]["problematicas_por_tipo"][
        "valores"
    ] == []


@pytest.mark.parametrize(
    ("perfil", "dashboard"),
    [
        ("ADMIN", "core:dashboard_admin"),
        ("GCM", "core:dashboard_gcm"),
        ("MEDIADOR", "core:dashboard_mediador"),
    ],
)
def test_t70_perfil_sem_permissao_e_redirecionado_para_seu_dashboard(
    client, django_user_model, perfil, dashboard
):
    conta = django_user_model.objects.create_user(
        username=f"t70-{perfil.lower()}",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome=f"Usuário {perfil}",
        matricula=f"T70-{perfil}",
        perfil=perfil,
        primeiro_acesso=False,
    )
    client.force_login(conta)

    response = client.get(reverse("core:dashboard_coordenador"))

    assert response.status_code == 302
    assert response.url == reverse(dashboard)


def test_t70_usuario_anonimo_e_redirecionado_para_login(client):
    response = client.get(reverse("core:dashboard_coordenador"))

    assert response.status_code == 302
    assert response.url == reverse("core:login")
