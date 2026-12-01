import pytest
from django.urls import reverse

from escolas.models import Escola, EscolaProblematica, TipoProblematica
from usuarios.models import Usuario


pytestmark = pytest.mark.django_db


@pytest.fixture
def cliente_coordenador(client, django_user_model):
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
def cenario_relatorio():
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


def test_t65_valida_total_geral_e_totais_por_categoria(
    cliente_coordenador, cenario_relatorio
):
    response = cliente_coordenador.get(reverse("core:relatorio_problematicas"))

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


def test_t65_filtros_restringem_registros_e_totais_ao_mesmo_conjunto(
    cliente_coordenador, cenario_relatorio
):
    escola = cenario_relatorio["escola_a"]
    tipo = cenario_relatorio["vandalismo"]
    response = cliente_coordenador.get(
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


def test_t65_consulta_sem_resultados_retorna_total_zero_e_sem_totais(
    cliente_coordenador, cenario_relatorio
):
    tipo_inexistente = TipoProblematica.objects.create(nome="Sem registros")
    response = cliente_coordenador.get(
        reverse("core:relatorio_problematicas"),
        {"tipo": tipo_inexistente.pk},
    )

    assert response.status_code == 200
    assert response.context["total_problematicas"] == 0
    assert response.context["totais_por_categoria"] == []
    assert response.context["page_obj"].object_list.count() == 0
    assert b"Nenhuma problem\xc3\xa1tica encontrada" in response.content
    assert b"Nenhuma problem\xc3\xa1tica encontrada para calcular os totais" in response.content
