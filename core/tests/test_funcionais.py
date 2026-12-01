from datetime import date, time, timedelta

import pytest
from django.urls import reverse
from django.utils import timezone

from escolas.models import Escola, EscolaProblematica, TipoProblematica
from usuarios.models import Usuario
from visitas.models import RondaVisita

pytestmark = pytest.mark.django_db


@pytest.fixture
def coordenador(django_user_model):
    conta = django_user_model.objects.create_user(
        username="10001",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome="Coordenador de Testes",
        matricula="10001",
        perfil="COORDENADOR",
        primeiro_acesso=False,
    )
    return conta


@pytest.fixture
def cliente_coordenador(client, coordenador):
    client.force_login(coordenador)
    return client


@pytest.fixture
def cenario_indicadores():
    hoje = timezone.localdate()
    escolas = [
        Escola.objects.create(
            nome="Escola Municipal Horizonte",
            polo=1,
            endereco="Rua das Acácias, 100",
        ),
        Escola.objects.create(
            nome="Escola Municipal Aurora",
            polo=2,
            endereco="Rua Secundária, 20",
        ),
        Escola.objects.create(
            nome="Escola Municipal Sem Visita",
            polo=3,
            endereco="Rua Terceira, 30",
        ),
    ]
    RondaVisita.objects.create(
        escola=escolas[0],
        equipe="A",
        data_visita=hoje,
        horario=time(8, 0),
    )
    RondaVisita.objects.create(
        escola=escolas[0],
        equipe="B",
        data_visita=hoje,
        horario=time(9, 0),
    )
    RondaVisita.objects.create(
        escola=escolas[1],
        equipe="C",
        data_visita=hoje,
        horario=time(10, 0),
    )
    vandalismo = TipoProblematica.objects.create(nome="Vandalismo")
    iluminacao = TipoProblematica.objects.create(nome="Iluminação insuficiente")
    EscolaProblematica.objects.create(
        escola=escolas[0], tipo_problematica=vandalismo
    )
    EscolaProblematica.objects.create(
        escola=escolas[1], tipo_problematica=vandalismo
    )
    EscolaProblematica.objects.create(
        escola=escolas[2], tipo_problematica=iluminacao
    )
    return escolas


def test_ca07_1_ca07_3_ca07_5_indicadores_correspondem_aos_registros(
    cliente_coordenador, cenario_indicadores
):
    """CA07.1, CA07.3 e CA07.5: valida os totais calculados pelo sistema."""
    response = cliente_coordenador.get(reverse("core:dashboard_coordenador"))

    assert response.status_code == 200
    assert response.context["total_escolas"] == 3
    assert response.context["total_visitas"] == 3
    assert response.context["total_problematicas"] == 3


def test_ca07_2_apresenta_quantidade_de_escolas_com_visitas(
    cliente_coordenador, cenario_indicadores
):
    """CA07.2: valida a quantidade distinta de escolas visitadas."""
    response = cliente_coordenador.get(reverse("core:dashboard_coordenador"))

    assert "escolas_visitadas" in response.context
    assert response.context["escolas_visitadas"] == 2
    assert "Escolas Visitadas" in response.content.decode()


def test_ca07_4_apresenta_principais_problematicas(
    cliente_coordenador, cenario_indicadores
):
    """CA07.4: valida os tipos de problemática ordenados por frequência."""
    response = cliente_coordenador.get(reverse("core:dashboard_coordenador"))

    resultado = list(response.context["problematicas_por_tipo"])
    assert resultado == [
        {"tipo_problematica__nome": "Vandalismo", "total": 2},
        {"tipo_problematica__nome": "Iluminação insuficiente", "total": 1},
    ]
    conteudo = response.content.decode()
    assert "Vandalismo" in conteudo
    assert "Iluminação insuficiente" in conteudo


def test_ca07_6_atualizacao_reflete_novos_registros(cliente_coordenador):
    """CA07.6: valida a atualização após escola, visita e problemática."""
    url = reverse("core:dashboard_coordenador")
    inicial = cliente_coordenador.get(url)
    assert inicial.context["total_escolas"] == 0
    assert inicial.context["total_visitas"] == 0

    escola = Escola.objects.create(
        nome="Escola Municipal Nova",
        polo=1,
        endereco="Rua Nova, 10",
    )
    RondaVisita.objects.create(
        escola=escola,
        equipe="A",
        data_visita=timezone.localdate(),
        horario=time(9, 0),
    )
    tipo = TipoProblematica.objects.create(nome="Muro danificado")
    EscolaProblematica.objects.create(escola=escola, tipo_problematica=tipo)

    atualizado = cliente_coordenador.get(url)
    assert atualizado.context["total_escolas"] == 1
    assert atualizado.context["total_visitas"] == 1
    assert atualizado.context["total_problematicas"] == 1
    assert list(atualizado.context["problematicas_por_tipo"]) == [
        {"tipo_problematica__nome": "Muro danificado", "total": 1}
    ]


def test_ca07_7_indicadores_sem_dados_apresentam_zero_ou_mensagem(
    cliente_coordenador,
):
    """CA07.7: valida zeros e mensagens quando não existem registros."""
    response = cliente_coordenador.get(reverse("core:dashboard_coordenador"))

    assert response.context["total_escolas"] == 0
    assert response.context["total_visitas"] == 0
    assert response.context["total_problematicas"] == 0
    conteudo = " ".join(response.content.decode().split())
    assert "Nenhuma escola ativa encontrada." in conteudo
    assert (
        "Nenhuma problemática ativa ou em acompanhamento encontrada."
        in conteudo
    )


def criar_escola_t70(nome, polo, *, ativa=True, bairro="Centro"):
    return Escola.objects.create(
        nome=nome,
        polo=polo,
        endereco=f"Rua {nome}, 10",
        bairro=bairro,
        ativa=ativa,
    )


def criar_visita_t70(escola, equipe, data):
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
    escola_a = criar_escola_t70("T70 Horizonte", 1)
    escola_b = criar_escola_t70("T70 Aurora", 2, bairro="Bancários")
    criar_escola_t70("T70 Sem visitas", 3)
    escola_inativa = criar_escola_t70("T70 Inativa", 4, ativa=False)

    criar_visita_t70(escola_a, "A", hoje)
    criar_visita_t70(escola_a, "B", hoje - timedelta(days=1))
    criar_visita_t70(escola_b, "A", hoje)
    criar_visita_t70(escola_inativa, "C", hoje)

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
    escola_a = criar_escola_t70("T70 Período A", 1)
    escola_b = criar_escola_t70("T70 Período B", 2)
    criar_visita_t70(escola_a, "A", hoje)
    criar_visita_t70(escola_a, "B", hoje - timedelta(days=1))
    criar_visita_t70(escola_b, "C", hoje - timedelta(days=2))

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


@pytest.fixture
def escolas_relatorio_ca12():
    return {
        "escola_a": Escola.objects.create(
            nome="Escola CA12 A",
            polo=1,
            endereco="Rua A, 10",
        ),
        "escola_b": Escola.objects.create(
            nome="Escola CA12 B",
            polo=2,
            endereco="Rua B, 20",
        ),
    }


@pytest.fixture
def cenario_relatorio_visitas(escolas_relatorio_ca12):
    visita_filtrada = RondaVisita.objects.create(
        escola=escolas_relatorio_ca12["escola_a"],
        equipe="A",
        data_visita=date(2026, 3, 10),
        horario=time(9, 0),
        tipo_visita="PALESTRA",
        relato="Atividade correspondente aos filtros.",
    )
    visita_fora_periodo = RondaVisita.objects.create(
        escola=escolas_relatorio_ca12["escola_a"],
        equipe="B",
        data_visita=date(2026, 4, 10),
        horario=time(10, 0),
        tipo_visita="ROTINA",
        relato="Atividade fora do período.",
    )
    visita_outra_escola = RondaVisita.objects.create(
        escola=escolas_relatorio_ca12["escola_b"],
        equipe="C",
        data_visita=date(2026, 3, 20),
        horario=time(11, 0),
        tipo_visita="EVENTO",
        relato="Atividade em outra escola.",
    )
    return {
        "visita_filtrada": visita_filtrada,
        "visita_fora_periodo": visita_fora_periodo,
        "visita_outra_escola": visita_outra_escola,
    }


def criar_usuario_ca12(django_user_model, perfil):
    conta = django_user_model.objects.create_user(
        username=f"relatorio-ca12-{perfil.lower()}",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome=f"Usuário {perfil}",
        matricula=f"CA12-{perfil}",
        perfil=perfil,
        primeiro_acesso=False,
    )
    return conta


@pytest.mark.parametrize("perfil", ["ADMIN", "COORDENADOR", "GCM"])
def test_ca12_1_perfis_autorizados_podem_acessar_relatorio(
    client, django_user_model, perfil
):
    client.force_login(criar_usuario_ca12(django_user_model, perfil))

    response = client.get(reverse("core:relatorio_visitas"))

    assert response.status_code == 200


def test_ca12_1_perfil_nao_autorizado_nao_pode_acessar_relatorio(
    client, django_user_model
):
    client.force_login(criar_usuario_ca12(django_user_model, "MEDIADOR"))

    response = client.get(reverse("core:relatorio_visitas"))

    assert response.status_code == 403


def test_ca12_2_e_ca12_4_relatorio_exibe_dados_e_total(
    client, django_user_model, cenario_relatorio_visitas
):
    client.force_login(
        criar_usuario_ca12(django_user_model, "COORDENADOR")
    )

    response = client.get(reverse("core:relatorio_visitas"))

    assert response.status_code == 200
    assert response.context["total_visitas"] == 3
    visita = cenario_relatorio_visitas["visita_filtrada"]
    conteudo = response.content.decode()
    assert visita.data_visita.strftime("%d/%m/%Y") in conteudo
    assert visita.escola.nome in conteudo
    assert visita.get_equipe_display() in conteudo
    assert visita.get_tipo_visita_display() in conteudo


def test_ca12_3_e_ca12_5_filtros_de_periodo_e_escola_restringem_resultados(
    client,
    django_user_model,
    escolas_relatorio_ca12,
    cenario_relatorio_visitas,
):
    client.force_login(
        criar_usuario_ca12(django_user_model, "COORDENADOR")
    )
    escola = escolas_relatorio_ca12["escola_a"]
    response = client.get(
        reverse("core:relatorio_visitas"),
        {
            "data_inicial": "2026-03-01",
            "data_final": "2026-03-31",
            "escola": escola.pk,
        },
    )

    assert response.status_code == 200
    assert response.context["total_visitas"] == 1
    resultados = list(response.context["page_obj"].object_list)
    assert [visita.pk for visita in resultados] == [
        cenario_relatorio_visitas["visita_filtrada"].pk
    ]
    conteudo = response.content.decode()
    assert "Atividade correspondente aos filtros." in conteudo
    assert "Atividade fora do período." not in conteudo
    assert "Atividade em outra escola." not in conteudo


def test_ca12_6_consulta_sem_resultados_informa_que_nao_ha_visitas(
    client, django_user_model, cenario_relatorio_visitas
):
    client.force_login(
        criar_usuario_ca12(django_user_model, "COORDENADOR")
    )
    response = client.get(
        reverse("core:relatorio_visitas"),
        {
            "data_inicial": "2025-01-01",
            "data_final": "2025-01-31",
        },
    )

    assert response.status_code == 200
    assert response.context["total_visitas"] == 0
    assert response.context["page_obj"].object_list.count() == 0
    assert (
        "Nenhuma visita encontrada com os filtros selecionados."
        in response.content.decode()
    )


@pytest.fixture
def cliente_coordenador_ca13(client, django_user_model):
    conta = django_user_model.objects.create_user(
        username="coordenador-t65",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome="Coordenador T65",
        matricula="T65-001",
        perfil="COORDENADOR",
        primeiro_acesso=False,
    )
    client.force_login(conta)
    return client


@pytest.fixture
def cenario_relatorio_problematicas():
    escola_a = Escola.objects.create(
        nome="Escola T65 A",
        polo=1,
        endereco="Rua A, 10",
    )
    escola_b = Escola.objects.create(
        nome="Escola T65 B",
        polo=2,
        endereco="Rua B, 20",
    )
    vandalismo = TipoProblematica.objects.create(nome="Vandalismo")
    iluminacao = TipoProblematica.objects.create(nome="Iluminação")

    registros = [
        EscolaProblematica.objects.create(
            escola=escola_a,
            tipo_problematica=vandalismo,
            observacoes="Portão danificado",
        ),
        EscolaProblematica.objects.create(
            escola=escola_b,
            tipo_problematica=vandalismo,
            situacao="EM_ACOMPANHAMENTO",
            observacoes="Reparo solicitado",
        ),
        EscolaProblematica.objects.create(
            escola=escola_a,
            tipo_problematica=iluminacao,
            situacao="RESOLVIDA",
            observacoes="Luminária substituída",
        ),
    ]
    return {
        "escola_a": escola_a,
        "vandalismo": vandalismo,
        "iluminacao": iluminacao,
        "registros": registros,
    }


def criar_usuario_ca13(django_user_model, perfil):
    conta = django_user_model.objects.create_user(
        username=f"relatorio-ca13-{perfil.lower()}",
        password="senha-segura-123",
    )
    Usuario.objects.create(
        user=conta,
        nome=f"Usuário {perfil}",
        matricula=f"CA13-{perfil}",
        perfil=perfil,
        primeiro_acesso=False,
    )
    return conta


@pytest.mark.parametrize("perfil", ["ADMIN", "COORDENADOR", "GCM"])
def test_ca13_1_perfis_autorizados_podem_acessar_relatorio(
    client, django_user_model, perfil
):
    client.force_login(criar_usuario_ca13(django_user_model, perfil))

    response = client.get(reverse("core:relatorio_problematicas"))

    assert response.status_code == 200


def test_ca13_1_perfil_nao_autorizado_nao_pode_acessar_relatorio(
    client, django_user_model
):
    client.force_login(criar_usuario_ca13(django_user_model, "MEDIADOR"))

    response = client.get(reverse("core:relatorio_problematicas"))

    assert response.status_code == 403


def test_ca13_2_relatorio_exibe_escola_categoria_descricao_e_data(
    cliente_coordenador_ca13, cenario_relatorio_problematicas
):
    response = cliente_coordenador_ca13.get(
        reverse("core:relatorio_problematicas")
    )

    assert response.status_code == 200
    registro = cenario_relatorio_problematicas["registros"][0]
    conteudo = response.content.decode()
    assert registro.escola.nome in conteudo
    assert registro.tipo_problematica.nome in conteudo
    assert registro.observacoes in conteudo
    assert registro.data_registro.strftime("%d/%m/%Y") in conteudo


def test_ca13_4_valida_total_geral_e_totais_por_categoria(
    cliente_coordenador_ca13, cenario_relatorio_problematicas
):
    response = cliente_coordenador_ca13.get(
        reverse("core:relatorio_problematicas")
    )

    assert response.status_code == 200
    assert response.context["total_problematicas"] == 3
    assert response.context["totais_por_categoria"] == [
        {"tipo_problematica__nome": "Iluminação", "total": 1},
        {"tipo_problematica__nome": "Vandalismo", "total": 2},
    ]
    assert sum(
        item["total"] for item in response.context["totais_por_categoria"]
    ) == response.context["total_problematicas"]

    conteudo = response.content.decode()
    assert "Totais por categoria" in conteudo
    assert "Iluminação" in conteudo
    assert "Vandalismo" in conteudo
    assert "Portão danificado" in conteudo


def test_ca13_3_e_ca13_5_filtros_restringem_registros_e_totais(
    cliente_coordenador_ca13, cenario_relatorio_problematicas
):
    escola = cenario_relatorio_problematicas["escola_a"]
    tipo = cenario_relatorio_problematicas["vandalismo"]
    response = cliente_coordenador_ca13.get(
        reverse("core:relatorio_problematicas"),
        {"escola": escola.pk, "tipo": tipo.pk},
    )

    assert response.status_code == 200
    assert response.context["total_problematicas"] == 1
    assert response.context["totais_por_categoria"] == [
        {"tipo_problematica__nome": "Vandalismo", "total": 1}
    ]
    registros_exibidos = list(response.context["page_obj"].object_list)
    assert len(registros_exibidos) == 1
    assert registros_exibidos[0].escola_id == escola.pk
    assert registros_exibidos[0].tipo_problematica_id == tipo.pk
    assert sum(
        item["total"] for item in response.context["totais_por_categoria"]
    ) == response.context["total_problematicas"]


def test_ca13_6_consulta_sem_resultados_informa_ausencia_de_registros(
    cliente_coordenador_ca13, cenario_relatorio_problematicas
):
    tipo_inexistente = TipoProblematica.objects.create(nome="Sem registros")
    response = cliente_coordenador_ca13.get(
        reverse("core:relatorio_problematicas"),
        {"tipo": tipo_inexistente.pk},
    )

    assert response.status_code == 200
    assert response.context["total_problematicas"] == 0
    assert response.context["totais_por_categoria"] == []
    assert response.context["page_obj"].object_list.count() == 0
    assert b"Nenhuma problem\xc3\xa1tica encontrada" in response.content
    assert (
        b"Nenhuma problem\xc3\xa1tica encontrada para calcular os totais"
        in response.content
    )
