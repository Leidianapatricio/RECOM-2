# Relatório de execução dos testes funcionais — Sprint 1

## Identificação

- **Projeto:** RECOM — Ronda Escolar Comunitária
- **Sprint:** 1
- **Data da execução:** 21/10/2026
- **Ferramenta:** Pytest 9.1.1 com pytest-django 4.14.0
- **Aplicação:** Django 6.0.3
- **Plataforma da execução:** Windows, Python 3.13.14

## Objetivo

Registrar o resultado da execução dos testes funcionais das funcionalidades
entregues na sprint 1:

- F01 — Cadastro e consulta de escolas;
- F02 — Problemáticas das escolas;
- F03 — Acompanhamento de visitas escolares;
- F04 — Visão inicial da atuação da RECOM.

## Especificação dos testes funcionais

Os casos abaixo descrevem o comportamento esperado antes da execução. Casos
parametrizados são executados mais de uma vez com dados diferentes, por isso a
quantidade de execuções é maior que a quantidade de casos especificados.

### F01 — Cadastro e consulta de escolas

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F01-01 | CA01.1 | Acessar o sistema | Abrir o cadastro de escola | O formulário apresenta Nome, Polo, Endereço, Gestor, Telefone, Monitoramento, Botão do Pânico, quantidades de alunos, Modalidade e Observações |
| CT-F01-02 | CA01.2 | Preparar um cadastro válido | Enviar separadamente Nome, Polo ou Endereço vazio | O campo é indicado como obrigatório e nenhuma escola é criada |
| CT-F01-03 | CA01.3 | Existir uma escola cadastrada | Enviar novo cadastro com o mesmo nome, mesmo alterando maiúsculas e minúsculas | O sistema informa a duplicidade e mantém apenas o registro original |
| CT-F01-04 | CA01.4 | Abrir o cadastro | Consultar as opções de Polo | São apresentadas somente as opções Polo 1 a Polo 9 |
| CT-F01-05 | CA01.5 | Abrir o cadastro | Consultar Monitoramento e Botão do Pânico | Ambos os campos apresentam somente Sim e Não |
| CT-F01-06 | CA01.6 | Preparar um cadastro válido | Informar valores negativos ou fracionários nas quantidades | O sistema rejeita os valores e não cria a escola |
| CT-F01-07 | CA01.7 e CA02.1 | Preparar dados válidos | Confirmar o cadastro e acessar a consulta | A escola é persistida e aparece na listagem |
| CT-F01-08 | CA02.2 | Existir uma escola cadastrada | Abrir os detalhes da escola selecionada | Os dados registrados são apresentados corretamente |
| CT-F01-09 | CA02.3 | Não existir escola cadastrada | Acessar a consulta | O sistema informa que nenhuma escola foi encontrada |

### F02 — Problemáticas das escolas

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F02-01 | CA03.1 | Não existir a escola indicada | Tentar acessar ou enviar o registro de problemática | O sistema impede a operação e nenhuma problemática é criada |
| CT-F02-02 | CA03.2–CA03.6 | Existir escola e tipo de problemática cadastrados | Informar tipo, situação e observações e confirmar | A problemática é persistida, vinculada à escola e disponibilizada para consulta |
| CT-F02-03 | CA03.3 | A escola já possuir uma problemática | Registrar uma problemática de outro tipo | Os dois registros permanecem vinculados à mesma escola |
| CT-F02-04 | CA04.1, CA04.2 e CA04.4 | Duas escolas possuírem problemáticas diferentes | Consultar uma das escolas | São exibidos tipo, situação e observações somente das problemáticas da escola selecionada |
| CT-F02-05 | CA04.3 | A escola não possuir problemáticas | Consultar seus detalhes | O sistema informa que não existem problemáticas registradas |

### F03 — Acompanhamento de visitas escolares

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F03-01 | CA05.1 | Preparar os demais dados da visita | Enviar o formulário sem selecionar escola | O sistema indica a obrigatoriedade e não cria a visita |
| CT-F03-02 | CA05.2 | Usuário coordenador autenticado | Abrir o registro de visita | O formulário disponibiliza campos obrigatórios de data e horário |
| CT-F03-03 | CA05.3 | Usuário coordenador autenticado | Consultar as opções de equipe | O formulário permite identificar a equipe responsável |
| CT-F03-04 | CA05.4 | Usuário coordenador autenticado | Abrir o registro de visita | O formulário disponibiliza situação encontrada e relato |
| CT-F03-05 | CA05.5 | Usuário coordenador autenticado | Abrir o registro de visita | O formulário disponibiliza o campo de providências adotadas |
| CT-F03-06 | CA05.6 | Usuário coordenador autenticado | Abrir o registro de visita | O formulário disponibiliza campo específico de observações complementares |
| CT-F03-07 | CA05.7 e CA05.8 | Existir uma escola cadastrada | Enviar uma visita válida e consultar a escola | A visita é vinculada à escola e incluída em seu histórico |
| CT-F03-08 | CA06.1, CA06.2 e CA06.5 | Duas escolas possuírem visitas diferentes | Consultar o histórico de uma escola | São exibidos data, horário, equipe, situação, relato e providências somente das visitas da escola selecionada |
| CT-F03-09 | CA06.3 | A escola possuir visitas em datas diferentes | Consultar o histórico | As visitas aparecem da mais recente para a mais antiga |
| CT-F03-10 | CA06.4 | A escola não possuir visitas | Consultar o histórico | O sistema informa que não existem visitas registradas |

### F04 — Visão inicial da atuação da RECOM

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F04-01 | CA07.1, CA07.3 e CA07.5 | Existirem escolas, visitas e problemáticas | Acessar a visão gerencial | Os totais de escolas, visitas e problemáticas correspondem aos registros existentes |
| CT-F04-02 | CA07.2 | Duas escolas distintas possuírem visitas | Acessar a visão gerencial | O indicador Escolas Visitadas apresenta o valor 2, sem duplicar escola com mais de uma visita |
| CT-F04-03 | CA07.4 | Existirem problemáticas de tipos diferentes | Acessar a visão gerencial | Os tipos são apresentados pela frequência de registros |
| CT-F04-04 | CA07.6 | A visão começar sem registros | Criar escola, visita e problemática e atualizar a visão | Os indicadores passam a refletir os novos registros |
| CT-F04-05 | CA07.7 | Não existirem registros | Acessar a visão gerencial | Os indicadores apresentam zero e as tabelas informam a ausência de dados |

## Resultado geral

| Situação | Quantidade |
|---|---:|
| Testes executados | 36 |
| Aprovados | 34 |
| Reprovados | 2 |
| Não executados | 0 |
| Percentual de aprovação | 94,4% |

O comando terminou com código de saída `1`, pois foram identificadas duas
não conformidades funcionais.

## Resultado por módulo

| Módulo | Funcionalidades | Aprovados | Reprovados | Resultado |
|---|---|---:|---:|---|
| Gestão de Escolas | F01 e F02 | 21 | 0 | Aprovado |
| Rondas e Visitas | F03 | 9 | 1 | Reprovado |
| Visão Gerencial | F04 | 4 | 1 | Reprovado |
| **Total** | **F01 a F04** | **34** | **2** | **Reprovado** |

## Rastreabilidade dos critérios de aceitação

| Critérios | Descrição resumida | Resultado | Evidência |
|---|---|---|---|
| CA01.1–CA01.7 | Cadastro de escola, campos, opções e validações | Aprovado | Todos os testes de cadastro passaram |
| CA02.1–CA02.3 | Consulta, detalhe e ausência de escolas | Aprovado | Todos os testes de consulta passaram |
| CA03.1–CA03.6 | Registro e vínculo de problemáticas | Aprovado | Todos os testes de registro passaram |
| CA04.1–CA04.4 | Consulta das problemáticas por escola | Aprovado | Todos os testes de histórico passaram |
| CA05.1–CA05.5 | Dados e vínculo do registro de visita | Aprovado | Os campos implementados e suas regras passaram |
| CA05.6 | Observações complementares da visita | **Reprovado** | O formulário não contém o campo `observacoes` |
| CA05.7–CA05.8 | Persistência e inclusão da visita no histórico | Aprovado | O registro apareceu no histórico da escola |
| CA06.1–CA06.5 | Conteúdo, ordem, ausência e vínculo do histórico | Aprovado | Todos os testes do histórico passaram |
| CA07.1 | Quantidade total de escolas | Aprovado | O total correspondeu aos registros criados |
| CA07.2 | Quantidade de escolas com visitas | **Reprovado** | O indicador `escolas_com_visitas` não é calculado nem exibido |
| CA07.3–CA07.7 | Visitas, problemáticas, atualização e ausência de dados | Aprovado | Os demais indicadores corresponderam aos registros |

## Não conformidades encontradas

### NC-01 — Ausência do campo de observações complementares

- **Funcionalidade:** F03 — Acompanhamento de visitas escolares
- **Critério:** CA05.6
- **Teste:** `test_ca05_6_formulario_disponibiliza_observacoes_complementares`
- **Resultado esperado:** o formulário deve disponibilizar um campo específico
  para observações complementares.
- **Resultado obtido:** o formulário possui os campos `escola`, `equipe`,
  `data_visita`, `horario`, `tipo_visita`, `situacao`, `relato` e
  `orientacoes`, mas não possui `observacoes`.
- **Situação:** reprovado.

### NC-02 — Ausência do indicador de escolas visitadas

- **Funcionalidade:** F04 — Visão inicial da atuação da RECOM
- **Critério:** CA07.2
- **Teste:** `test_ca07_2_apresenta_quantidade_de_escolas_com_visitas`
- **Resultado esperado:** o dashboard deve calcular e apresentar a quantidade
  distinta de escolas que possuem visitas registradas.
- **Resultado obtido:** o contexto do dashboard não contém
  `escolas_com_visitas` e a interface não apresenta o indicador
  “Escolas Visitadas”.
- **Situação:** reprovado.

## BDDs verificados

| User Story | Cenário | Resultado |
|---|---|---|
| US01 | Cadastro com dados válidos | Aprovado |
| US01 | Campos obrigatórios | Aprovado |
| US01 | Escola já cadastrada | Aprovado |
| US02 | Consulta de escola cadastrada | Aprovado |
| US02 | Ausência de escolas cadastradas | Aprovado |
| US03 | Registro de problemática | Aprovado |
| US03 | Escola não informada | Aprovado conforme o vínculo definido pela URL |
| US03 | Múltiplas problemáticas | Aprovado |
| US04 | Consulta de problemáticas registradas | Aprovado |
| US04 | Ausência de problemáticas | Aprovado |
| US05 | Registro de visita | Aprovado |
| US05 | Escola não informada | Aprovado |
| US05 | Inclusão da visita no histórico | Aprovado |
| US06 | Consulta do histórico | Aprovado |
| US06 | Organização do histórico | Aprovado em ordem cronológica decrescente |
| US06 | Ausência de visitas | Aprovado |
| US07 | Apresentação dos indicadores | **Reprovado devido ao CA07.2** |
| US07 | Correspondência dos indicadores | **Reprovado devido ao CA07.2** |
| US07 | Ausência de dados | Aprovado para os indicadores implementados |
| US07 | Atualização dos indicadores | Aprovado para os indicadores implementados |

## Testes unitários do back-end

Os testes deste grupo verificam regras dos modelos, validações dos formulários,
valores padrão, relacionamentos e consultas usadas nos indicadores. Eles são
mantidos nos arquivos `test_unitarios.py` de cada módulo.

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Gestão de Escolas | 10 | 10 | 0 |
| Rondas e Visitas | 10 | 10 | 0 |
| Visão Gerencial | 3 | 3 | 0 |
| **Total** | **23** | **23** | **0** |

Os 23 testes foram aprovados. Como parte deles utiliza o ORM e o banco de dados
de teste do Django, tecnicamente alguns também possuem características de teste
de integração. Neste projeto acadêmico, eles foram classificados como unitários
do back-end porque exercitam diretamente modelos, formulários e consultas, sem
percorrer a interface do usuário.

## Testes unitários do front-end

Os testes deste grupo verificam campos, opções, validações do navegador,
mensagens, atualização visual e os principais fluxos apresentados nas páginas.
Eles são mantidos nos arquivos `test_frontend.py` e executados com Selenium no
Chrome em modo headless.

### Comando executado

```powershell
python -m pytest escolas/tests/test_frontend.py visitas/tests/test_frontend.py core/tests/test_frontend.py -m selenium -v -p no:cacheprovider
```

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Gestão de Escolas | 5 | 5 | 0 |
| Rondas e Visitas | 4 | 4 | 0 |
| Visão Gerencial | 3 | 3 | 0 |
| **Total** | **12** | **12** | **0** |

Os 12 testes foram aprovados.

### Limitação da classificação

Esses testes não são unitários de front-end no sentido técnico estrito. O
Selenium abre um navegador real, inicia o servidor de testes do Django e, em
alguns cenários, utiliza o banco de dados. Por isso, eles também podem ser
classificados como testes de interface ou testes de integração de ponta a ponta.

O front-end atual é formado principalmente por templates renderizados pelo
Django e possui pouca lógica JavaScript isolada. Não há, portanto, unidades de
JavaScript suficientes para uma suíte unitária independente. A denominação
“testes unitários do front-end” foi mantida para seguir a organização acadêmica
solicitada, enquanto esta observação registra a limitação metodológica.

## Conclusão

Os testes confirmaram o funcionamento dos fluxos de escolas, problemáticas,
registro e histórico de visitas e dos indicadores já implementados. A sprint 1
apresentou duas não conformidades: ausência do campo de observações
complementares da visita e ausência do indicador de escolas com visitas. Os
testes correspondentes permanecerão reprovados até que os comportamentos sejam
implementados e validados em uma nova execução.

---

# Relatório de execução dos testes — Sprint 2

## Identificação

- **Projeto:** RECOM — Ronda Escolar Comunitária
- **Sprint:** 2
- **Data da execução:** 21/10/2026
- **Ferramenta:** Pytest 9.1.1 com pytest-django 4.14.0 e Selenium
- **Aplicação:** Django 6.0.3
- **Plataforma da execução:** Windows, Python 3.13.14, Chrome 155

## Objetivo

Registrar o resultado da execução dos testes das funcionalidades entregues na
sprint 2:

- F05 — Gerenciar Cartão Programa;
- F06 — Gerenciar Usuários;
- F07 — Gerenciar Acesso ao Sistema.

## Especificação dos testes funcionais

Os casos abaixo descrevem os comportamentos esperados das User Stories US08 a
US11. Casos parametrizados são executados mais de uma vez com dados diferentes,
por isso a quantidade de execuções pode ser maior que a quantidade de funções de
teste.

### F05 — Gerenciar Cartão Programa

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F05-01 | CA08.1 | Coordenador autenticado e plantão cadastrado | Acessar a criação do cartão | O cadastro é apresentado ao Coordenador RECOM |
| CT-F05-02 | CA08.1 | Mediador autenticado | Tentar acessar a criação do cartão | O acesso ao cadastro é impedido |
| CT-F05-03 | CA08.2 e CA08.9 | Existir plantão e coordenador ativo | Informar observações e confirmar o cartão | O cartão registra data, responsável e observações |
| CT-F05-04 | CA08.3, CA08.4, CA08.7 e CA08.10 | Existirem cartão, viatura, efetivo e escola | Registrar duas missões e consultar o cartão | As missões são vinculadas e disponibilizadas para consulta |
| CT-F05-05 | CA08.8 | Existir um Cartão Programa | Enviar missão sem os campos obrigatórios | Os erros são indicados e a missão não é criada |
| CT-F05-06 | CA08.3 e CA08.8 | Existir plantão sem missões | Confirmar e consultar o cartão | O cartão sem missão não deve ser concluído ou disponibilizado |
| CT-F05-07 | CA08.4 | Coordenador autenticado | Abrir o cadastro de missão | O formulário apresenta horário, local ou escola, viatura/efetivo e tipo |
| CT-F05-08 | CA08.6 | Existir GCM ativo escalado em uma viatura | Associar a viatura à missão | O GCM responsável fica associado à missão pelo efetivo da viatura |
| CT-F05-09 | CA09.1, CA09.3 e CA09.4 | Existir cartão completo | Consultar a listagem e o detalhe como coordenador | São apresentados data, responsável, missão, horário, local, tipo e efetivo |
| CT-F05-10 | CA09.2 e CA09.6 | GCM escalado em uma viatura | Acessar Meu Cartão Programa | Somente cartões e missões da viatura do GCM são apresentados |
| CT-F05-11 | CA09.6 | GCM autenticado | Tentar acessar a listagem gerencial | O acesso à consulta completa é impedido |
| CT-F05-12 | CA09.5 | Existirem cartões em datas e escolas diferentes | Filtrar por data e escola | Somente os cartões correspondentes são apresentados |
| CT-F05-13 | CA09.7 | Existirem cartões sem correspondência com o filtro | Consultar com critérios inexistentes | A consulta fica vazia e informa que nenhum cartão foi encontrado |
| CT-F05-14 | CA09.7 | Não existir cartão cadastrado | Acessar a consulta | O sistema informa a ausência de cartões |

### F06 — Gerenciar Usuários

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F06-01 | CA10.1, CA10.3 e CA10.6 | Administrador autenticado | Abrir o cadastro de usuário | São apresentados os campos básicos, opcionais e os quatro perfis permitidos |
| CT-F06-02 | CA10.1, CA10.3, CA10.6 e CA10.7 | Preparar dados válidos | Confirmar o cadastro | O perfil e a conta são criados com os dados informados e situação ativa |
| CT-F06-03 | CA10.2 e CA10.9 | Preparar um cadastro válido | Enviar separadamente nome, matrícula ou perfil vazio | O campo é indicado como obrigatório e nenhum usuário é criado |
| CT-F06-04 | CA10.4 e CA10.9 | Existir usuário com a matrícula informada | Tentar cadastrar outro usuário com a mesma matrícula | A duplicidade é informada e apenas o registro original permanece |
| CT-F06-05 | CA10.5 e CA10.9 | Existir usuário com o CPF informado | Tentar cadastrar outro usuário com o mesmo CPF | A duplicidade é informada e o novo registro não é criado |
| CT-F06-06 | CA10.8 | Preparar dados válidos | Concluir o cadastro | A conta recebe a senha provisória 1234 e fica marcada para primeiro acesso |

### F07 — Gerenciar Acesso ao Sistema

| ID | Critérios | Pré-condição e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-F07-01 | CA11.1 e CA11.2 | Usuário ativo com matrícula e senha válidas | Realizar o login | O usuário é autenticado e acessa a área correspondente ao perfil |
| CT-F07-02 | CA10.8 e CA11.2 | Usuário ativo com senha inicial 1234 | Realizar o primeiro login | O usuário é autenticado e direcionado para definir nova senha |
| CT-F07-03 | CA11.3 e CA11.4 | Existir usuário ativo | Informar matrícula inexistente ou senha incorreta | A autenticação é impedida e a mensagem de credenciais inválidas é apresentada |
| CT-F07-04 | CA11.5 e CA11.6 | Existir perfil RECOM inativo | Informar matrícula e senha corretas | O acesso é impedido e o sistema informa que o usuário está inativo |

## Resultado geral dos testes funcionais

| Situação | Quantidade |
|---|---:|
| Testes executados | 27 |
| Aprovados | 23 |
| Reprovados | 4 |
| Não executados | 0 |
| Percentual de aprovação | 85,2% |

O conjunto funcional terminou com código de saída `1`, pois foram identificadas
quatro execuções reprovadas relacionadas a quatro comportamentos não atendidos.

## Resultado por módulo

| Módulo | Funcionalidades | Executados | Aprovados | Reprovados | Resultado |
|---|---|---:|---:|---:|---|
| Cartão Programa | F05 | 14 | 11 | 3 | Reprovado |
| Gestão de Usuários | F06 | 8 | 8 | 0 | Aprovado |
| Acesso ao Sistema | F07 | 5 | 4 | 1 | Reprovado |
| **Total** | **F05 a F07** | **27** | **23** | **4** | **Reprovado** |

## Rastreabilidade dos critérios de aceitação

| Critérios | Descrição resumida | Resultado | Evidência |
|---|---|---|---|
| CA08.1–CA08.2 | Permissão, data e responsável pelo cartão | Aprovado | O coordenador acessou e ficou registrado como responsável pelo plantão |
| CA08.3 | Uma ou mais missões por cartão | **Reprovado parcialmente** | Múltiplas missões são aceitas, mas o cartão também é disponibilizado sem nenhuma missão |
| CA08.4 | Dados operacionais da missão | Aprovado | O formulário apresenta horário, escola/local, endereço, viatura/efetivo e tipo |
| CA08.5 | Tipos de missão exigidos | **Reprovado** | A opção Entrada não está disponível |
| CA08.6–CA08.7 | GCMs ativos e associação com escola | Aprovado | O efetivo é vinculado pela viatura e a missão aceita escola cadastrada |
| CA08.8 | Bloqueio de cadastro incompleto | **Reprovado parcialmente** | A missão incompleta é bloqueada, mas o cartão sem missão é disponibilizado |
| CA08.9–CA08.10 | Observações, persistência e consulta | Aprovado | Observações, cartão e missões válidas foram persistidos e consultados |
| CA09.1–CA09.4 | Consultas do coordenador e do GCM | Aprovado | Cada perfil visualizou os cartões, missões e informações permitidas |
| CA09.5 | Filtros por data e escola/local | **Reprovado** | A tela não possui os filtros e a view ignora os parâmetros de consulta |
| CA09.6 | Permissões dos resultados | Aprovado | O GCM visualizou somente missões de sua viatura e não acessou a gestão completa |
| CA09.7 | Mensagem quando não houver resultado | **Reprovado parcialmente** | A consulta vazia sem cartões possui mensagem, mas filtros sem correspondência não são aplicados |
| CA10.1–CA10.9 | Cadastro, campos, unicidade, perfis, situação e senha inicial | Aprovado | Todos os testes de cadastro de usuário passaram |
| CA11.1 | Login por matrícula e senha | Aprovado | O mecanismo autenticou as credenciais válidas |
| CA11.2 | Acesso com credenciais válidas | **Reprovado parcialmente** | O Mediador é autenticado, mas sua página de destino retorna erro 500 |
| CA11.3–CA11.4 | Credenciais inválidas | Aprovado | O acesso foi impedido com mensagem apropriada |
| CA11.5–CA11.6 | Usuário inativo | Aprovado | O perfil inativo teve o acesso bloqueado e recebeu mensagem específica |

## Não conformidades encontradas

### NC-03 — Ausência do tipo de missão Entrada

- **Funcionalidade:** F05 — Gerenciar Cartão Programa
- **Critério:** CA08.5
- **Testes:** `test_ca08_5_tipos_contemplam_atividades_operacionais_obrigatorias`
  e `test_tipos_de_missao_exibem_atividades_previstas`
- **Resultado esperado:** as opções devem incluir Entrada, Saída, Visita de
  Rotina e Rondas com PB.
- **Resultado obtido:** Saída, Visita de Rotina e Rondas com PB estão
  disponíveis, mas Entrada não foi implementada.
- **Situação:** reprovado.

### NC-04 — Cartão Programa disponibilizado sem missão

- **Funcionalidade:** F05 — Gerenciar Cartão Programa
- **Critérios:** CA08.3 e CA08.8
- **Teste:** `test_bdd_campos_obrigatorios_cartao_sem_missao_nao_deve_ser_concluido`
- **Resultado esperado:** o Cartão Programa deve possuir ao menos uma missão
  antes de sua conclusão e disponibilização.
- **Resultado obtido:** o cartão é persistido e aparece na consulta mesmo sem
  missão cadastrada.
- **Situação:** reprovado.

### NC-05 — Ausência de filtros na consulta de cartões

- **Funcionalidade:** F05 — Gerenciar Cartão Programa
- **Critério:** CA09.5
- **Testes:** `test_bdd_consulta_por_filtros_restringe_por_data_e_escola` e
  `test_consulta_disponibiliza_filtros_de_data_e_escola_local`
- **Resultado esperado:** a consulta deve permitir filtrar por data e por
  escola ou local.
- **Resultado obtido:** a interface não apresenta os controles e a view retorna
  todos os cartões mesmo quando recebe parâmetros de filtro.
- **Situação:** reprovado.

### NC-06 — Consulta filtrada sem mensagem de ausência

- **Funcionalidade:** F05 — Gerenciar Cartão Programa
- **Critério:** CA09.7
- **Teste:** `test_bdd_nenhum_resultado_encontrado_informa_ausencia`
- **Resultado esperado:** uma consulta sem correspondência deve ficar vazia e
  informar que nenhum Cartão Programa foi encontrado.
- **Resultado obtido:** como os filtros não são aplicados, cartões não
  correspondentes continuam sendo apresentados e a mensagem não aparece.
- **Situação:** reprovado.

### NC-07 — Painel do Mediador inexistente após autenticação

- **Funcionalidade:** F07 — Gerenciar Acesso ao Sistema
- **Critério:** CA11.2
- **Testes:** `test_bdd_autenticacao_valida_permite_acesso` e
  `test_bdd_autenticacao_valida_direciona_para_area_do_perfil`
- **Resultado esperado:** o Mediador com matrícula e senha válidas deve ser
  autenticado e acessar sua área no sistema.
- **Resultado obtido:** a autenticação e o redirecionamento são realizados, mas
  `/dashboard/mediador/` retorna HTTP 500 porque o template
  `dashboard/mediador.html` não existe.
- **Situação:** reprovado.

## BDDs verificados

| User Story | Cenário | Resultado |
|---|---|---|
| US08 | Cadastro com dados válidos | Aprovado para cartão contendo missões válidas |
| US08 | Campos obrigatórios | **Reprovado parcialmente: o cartão pode ser disponibilizado sem missão** |
| US08 | Missão operacional | Aprovado para os campos; **CA08.5 reprovado pela ausência de Entrada** |
| US08 | Associação do efetivo | Aprovado por meio da viatura e seus GCMs ativos |
| US09 | Consulta de Cartões Programa cadastrados | Aprovado para Coordenador e GCM conforme as permissões |
| US09 | Consulta por filtros | **Reprovado** |
| US09 | Nenhum resultado encontrado | **Reprovado para consulta filtrada** |
| US10 | Cadastro com dados válidos | Aprovado |
| US10 | Campos obrigatórios | Aprovado |
| US10 | Matrícula já cadastrada | Aprovado |
| US10 | Definição da senha inicial | Aprovado |
| US11 | Autenticação com dados válidos | **Reprovado para o perfil Mediador devido ao erro 500** |
| US11 | Matrícula ou senha inválida | Aprovado |
| US11 | Usuário inativo | Aprovado |

## Testes unitários do back-end

Os testes deste grupo verificam diretamente modelos, formulários, valores
padrão, relacionamentos e validações dos módulos da sprint 2.

### Comando de execução

```powershell
python -m pytest cartao_programa/tests/test_unitarios.py usuarios/tests/test_unitarios.py -v
```

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Cartão Programa | 14 | 13 | 1 |
| Gestão de Usuários e Acesso | 13 | 13 | 0 |
| **Total** | **27** | **26** | **1** |

A reprovação do Cartão Programa corresponde à ausência da opção Entrada entre
os tipos de missão do CA08.5. Os testes de usuários e autenticação que exercitam
diretamente modelos e formulários foram aprovados.

## Testes unitários do front-end

Os testes deste grupo exercitam os formulários e fluxos visíveis no Chrome em
modo headless com Selenium. A denominação acadêmica foi mantida, embora esses
casos também sejam testes de interface e integração de ponta a ponta.

### Comando de execução

```powershell
python -m pytest cartao_programa/tests/test_frontend.py usuarios/tests/test_frontend.py -m selenium -v
```

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Cartão Programa | 7 | 5 | 2 |
| Gestão de Usuários e Acesso | 9 | 8 | 1 |
| **Total** | **16** | **13** | **3** |

As reprovações de interface confirmaram a ausência do tipo Entrada, a ausência
dos filtros de consulta de cartões e o erro 500 apresentado depois do login do
Mediador. As falhas transitórias de sincronização inicialmente observadas nos
testes de campos obrigatórios e credenciais inválidas foram corrigidas e esses
testes passaram na execução final.

## Conclusão da sprint 2

Os testes confirmaram o cadastro de usuários, as validações de matrícula e CPF,
a senha inicial, o primeiro acesso, o bloqueio de credenciais inválidas e de
usuários inativos, bem como os principais fluxos de criação e consulta do
Cartão Programa. Foram registradas cinco não conformidades distintas: ausência
do tipo de missão Entrada, disponibilização de cartão sem missão, ausência de
filtros, ausência de resultado adequado para filtros sem correspondência e erro
500 no painel do Mediador. Os testes correspondentes permanecerão reprovados
até que esses comportamentos sejam corrigidos e submetidos a uma nova execução.

---

# Relatório de execução dos testes — Sprint 3

## Identificação

- **Projeto:** RECOM — Ronda Escolar Comunitária
- **Data da validação:** 01/12/2026
- **Escopo:** relatórios de atividades e problemáticas, indicadores gerenciais,
  execução da suíte de QA e verificação de disponibilidade do protótipo.
- **Ferramentas:** Pytest, pytest-django e Selenium/Chrome para testes de
  interface.
- **Ambiente:** Windows, Python 3.13, Django 6.0.3.
- **Protótipo em produção:** <https://recomgcmjp.vercel.app/>

## Objetivo

Registrar os testes funcionais, de back-end e de interface executados na
Sprint 3 para relatórios e indicadores gerenciais, além do checklist de QA
(CA15) e da verificação inicial de disponibilidade do protótipo (CA16).

A aplicação publicada foi consultada somente por uma requisição HTTP GET. Não
foram realizadas alterações na aplicação, nos dados ou na configuração de
produção.

## Como executar os testes no terminal

Execute os testes por grupo a partir da raiz do repositório, no PowerShell:

```powershell
python -m pytest --ds=recom.settings -v core\tests\test_funcionais.py
python -m pytest --ds=recom.settings -v core\tests\test_unitarios.py
python -m pytest --ds=recom.settings -v core\tests\test_frontend.py
```

Para executar todos os testes do módulo `core` em uma única execução:

```powershell
python -m pytest --ds=recom.settings -v core\tests
```

Para executar um teste individual, acrescente `::nome_do_teste` ao caminho do
arquivo. Por exemplo:

```powershell
python -m pytest --ds=recom.settings -v "core\tests\test_funcionais.py::test_ca12_2_e_ca12_4_relatorio_exibe_dados_e_total"
```

Os testes de `test_frontend.py` usam Selenium e precisam de Chrome e
ChromeDriver/WebDriver disponíveis. O marcador `selenium` ainda não está
registrado em uma configuração do pytest; isso gera um aviso, mas não impede a
execução.

## Especificação dos testes funcionais

Os casos planejados anteriormente em `SPRINT3_TEST_CASES.md` foram
incorporados abaixo para manter a especificação e os resultados em um único
relatório. Os cenários são organizados por User Story; os resultados da
execução são consolidados nas seções posteriores.

### US12 — Relatório de atividades

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US12-01 | CA12.1 | Coordenador autenticado; registros de atividades existentes | Abrir o relatório de atividades | Acesso permitido e relatório exibido |
| CT-US12-02 | CA12.1 | Mediador autenticado | Tentar abrir o relatório | Acesso negado, com redirecionamento ou mensagem apropriada |
| CT-US12-03 | CA12.2 | Atividades de tipos diferentes, com datas, escolas/locais e equipes conhecidos | Consultar o relatório | Cada linha apresenta data, escola ou local, equipe e tipo disponíveis |
| CT-US12-04 | CA12.3 | Atividades em períodos distintos | Filtrar por datas inicial e final | Somente registros no intervalo, incluindo as datas limite |
| CT-US12-05 | CA12.3 | Atividades em escolas/locais diferentes | Filtrar por uma escola | Somente registros associados à escola selecionada |
| CT-US12-06 | CA12.4 | Atividades dentro e fora dos filtros | Consultar com filtros | O total corresponde aos resultados filtrados, sem depender da paginação |
| CT-US12-07 | CA12.5 | Atividades de várias datas e escolas | Aplicar filtros combinados | Todas as linhas exibidas correspondem aos filtros selecionados |
| CT-US12-08 | CA12.6 | Nenhuma atividade corresponde ao filtro | Consultar o relatório | Lista vazia e informação de que nenhum resultado foi encontrado |
| CT-US12-09 | CA12.1 | GCM escalado em viatura com atividades próprias e de outras equipes | Abrir o relatório | Acesso permitido somente aos registros autorizados para o GCM |

### US13 — Relatório de problemáticas escolares

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US13-01 | CA13.1 | Administrador, Coordenador ou GCM autenticado | Abrir o relatório | Acesso permitido conforme o perfil autorizado |
| CT-US13-02 | CA13.1 | Mediador autenticado | Tentar abrir o relatório | Acesso negado, com redirecionamento ou mensagem apropriada |
| CT-US13-03 | CA13.2 | Problemáticas com escola, categoria, observação e data de registro | Consultar o relatório | Cada resultado apresenta escola, categoria, descrição e data disponíveis |
| CT-US13-04 | CA13.3 | Problemáticas em escolas diferentes | Filtrar por escola | Permanecem somente registros da escola selecionada |
| CT-US13-05 | CA13.3 | Problemáticas de categorias diferentes | Filtrar por categoria | Permanecem somente registros da categoria selecionada |
| CT-US13-06 | CA13.4 | Registros de pelo menos duas categorias | Consultar o relatório | Totais por categoria correspondem aos registros; a soma corresponde ao total geral |
| CT-US13-07 | CA13.5 | Registros dentro e fora dos filtros | Filtrar por escola e categoria | Registros e totais refletem o mesmo conjunto filtrado |
| CT-US13-08 | CA13.6 | Nenhuma problemática corresponde ao filtro | Consultar o relatório | Lista/totais vazios ou zero e mensagem de ausência |

### US14 — Indicadores gerenciais consolidados

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US14-01 | CA14.1 | Escolas ativas e inativas cadastradas | Abrir o dashboard autorizado | Total de escolas e indicadores de ativas/inativas correspondem ao cadastro |
| CT-US14-02 | CA14.2 | Uma escola possui várias visitas e outra uma visita | Consultar escolas visitadas | Cada escola é contada uma única vez no período |
| CT-US14-03 | CA14.3 | Visitas em mais de uma data | Consultar o dashboard | Total de visitas corresponde aos registros no período |
| CT-US14-04 | CA14.4 | Problemáticas ativas, em acompanhamento e resolvidas | Consultar o dashboard | Total de problemáticas corresponde aos registros existentes |
| CT-US14-05 | CA14.5 | Problemáticas de categorias diferentes | Consultar a distribuição | Totais por categoria correspondem aos registros representados |
| CT-US14-06 | CA14.6 | Visitas dentro e fora de um intervalo conhecido | Selecionar período personalizado | Indicadores e gráficos de visitas/cobertura refletem o intervalo |
| CT-US14-07 | CA14.7 | Dados suficientes para os gráficos | Comparar gráficos com registros e indicadores | Rótulos e valores correspondem aos agrupamentos |
| CT-US14-08 | CA14.8 | Não existem registros | Abrir o dashboard sem filtros restritivos | Totais zero, sem divisão por zero, e estados vazios adequados |
| CT-US14-09 | CA14.9 | Coordenador, GCM, Mediador, Administrador e usuário anônimo | Acessar o dashboard do Coordenador | Acesso conforme as regras; anônimo é encaminhado ao login |

### Regressão de pendências anteriores

| ID | Critério relacionado | Pré-condições e ação | Resultado esperado |
|---|---|---|---|
| CT-REG-01 | CA05.6 / T80 | Coordenador abre o formulário de visita | Campo de observações complementares disponível e conteúdo salvável |
| CT-REG-02 | CA07.2 / T81 | Duas escolas visitadas, uma com várias visitas; abrir o dashboard | Indicador conta escolas distintas, sem duplicidade |
| CT-REG-03 | CA08.5 / Sprint 2 | Coordenador abre formulário de missão | Tipo “Entrada” disponível |
| CT-REG-04 | CA08.3/CA08.8 / T82 | Plantão válido sem missão; tentar concluir o cartão | Conclusão bloqueada até haver missão válida |
| CT-REG-05 | CA09.5 / Sprint 2 | Cartões em datas e escolas/locais diferentes; filtrar | Somente cartões correspondentes aos filtros são exibidos |
| CT-REG-06 | CA09.7 / T84 | Cartões existem, mas nenhum corresponde ao filtro | Lista vazia e mensagem de ausência |
| CT-REG-07 | CA11.2 / T85 | Mediador ativo autentica-se e abre sua área | Login e painel do Mediador carregam sem erro |

## Resultado por módulo

### Comando executado

```powershell
python -m pytest --ds=recom.settings -q core\tests
```

| Módulo/grupo | Arquivo | Executados | Aprovados | Reprovados | Resultado |
|---|---|---:|---:|---:|---|
| Dashboard — regressão CA07 | `core/tests/test_funcionais.py` | 5 | 5 | 0 | Aprovado |
| Relatório de atividades — US12 | `core/tests/test_funcionais.py` | 7 | 7 | 0 | Aprovado |
| Relatório de problemáticas — US13 | `core/tests/test_funcionais.py` | 8 | 8 | 0 | Aprovado |
| Indicadores consolidados — T70 | `core/tests/test_funcionais.py` | 7 | 7 | 0 | Aprovado |
| Testes unitários do back-end | `core/tests/test_unitarios.py` | 3 | 3 | 0 | Aprovado |
| Testes de interface | `core/tests/test_frontend.py` | 3 | 3 | 0 | Aprovado |
| **Total** | **Módulo `core`** | **33** | **33** | **0** | **Aprovado** |

A execução terminou com código de saída `0`. O pytest emitiu um aviso não
bloqueante porque o marcador `selenium` não está registrado.

## Rastreabilidade dos critérios de aceitação

| Critério | Resultado | Evidência/observação |
|---|---|---|
| CA12.1–CA12.6 | Aprovado nos cenários automatizados | Acesso, conteúdo, filtros combinados, total e consulta vazia cobertos; CT-US12-09 ainda não tem teste de isolamento por GCM |
| CA13.1–CA13.6 | Aprovado nos cenários automatizados | Acesso, conteúdo, totais, filtros combinados e consulta vazia cobertos |
| CA14.1 | Parcial | T70 verifica total e escolas ativas; falta assertion explícita do total de inativas |
| CA14.2–CA14.9 | Aprovado nos cenários automatizados | Escolas distintas, totais, categorias, período, gráficos, estado vazio e permissões |
| CA15.1 | Concluído | Testes funcionais da Sprint 3 executados |
| CA15.2 | Concluído | Testes de back-end, funcionais e de interface executados |
| CA15.3 | Concluído | Falhas iniciais registradas e classificadas como assertions desatualizadas |
| CA15.4 | Parcial | CA07.2 revalidado; pendências anteriores ainda requerem reexecução específica |
| CA15.5 | Concluído para esta validação | Suíte de `core` reexecutada após os ajustes: 33/33 aprovados |
| CA15.6 | Concluído | Resultados e pendências registrados neste relatório |
| CA16.1 | Verificado parcialmente | Página inicial de produção respondeu HTTP 200; outras rotas não verificadas |
| CA16.2–CA16.5 | Não avaliados | Sem credenciais de avaliador ou sessão de avaliação; dados e feedback não auditados |
| CA16.6 | Parcial | Limitações e itens não revalidados documentados abaixo |

### Checklist CA15 — execução de testes e correção de falhas

| Critério | Situação | Evidência / pendência |
|---|---|---|
| CA15.1 — Executar testes funcionais da Sprint 3 | **Concluído** | Testes funcionais de relatórios e indicadores executados; aprovados |
| CA15.2 — Executar testes automatizados de back-end e interface | **Concluído** | 33 testes de `core`, incluindo testes funcionais, unitários e Selenium, aprovados |
| CA15.3 — Registrar falhas identificadas | **Concluído** | Quatro falhas iniciais de assertions obsoletas foram registradas acima e classificadas como divergência de expectativa, não defeito funcional |
| CA15.4 — Corrigir pendências priorizadas de sprints anteriores | **Parcial** | CA07.2 foi revalidado e aprovado. Pendências históricas de Sprint 1/2 não foram todas reexecutadas nesta validação; não são declaradas corrigidas sem nova evidência |
| CA15.5 — Reexecutar testes afetados pelas correções | **Concluído para esta validação** | A suíte completa de `core` foi reexecutada após os ajustes e passou: 33/33 |
| CA15.6 — Documentar resultados e pendências | **Concluído** | Resultados, limitações e itens não revalidados registrados neste relatório |

#### Pendências anteriores que exigem revalidação

O relatório histórico da Sprint 2 registrou NC-03 a NC-07: tipo de missão
Entrada ausente; cartão disponibilizado sem missão; filtros da consulta de
cartões ausentes; consulta filtrada sem mensagem adequada; e erro 500 no painel
do Mediador. Esses pontos não foram abrangidos pela execução de `core/tests`
em 01/12/2026. Seus status permanecem **não revalidados nesta execução**; a
conclusão histórica da Sprint 2 não deve ser interpretada como confirmação do
estado atual do código.

A NC-02 da Sprint 1, referente ao indicador de escolas visitadas, foi
revalidada na Sprint 3 e está **aprovada**. A NC-01 da Sprint 1 e os demais
itens de regressão listados acima continuam sem revalidação nesta execução.

### Checklist CA16 — protótipo para avaliação

Foi feita somente uma consulta HTTP GET à página inicial da aplicação indicada.
Em 01/12/2026, ela respondeu **HTTP 200** e apresentou o título
“RECOM - Ronda Escolar Comunitária”. Nenhuma operação de escrita ou alteração
foi feita na aplicação em produção.

| Critério | Situação | Evidência / pendência |
|---|---|---|
| CA16.1 — Disponibilizar versão acessível | **Verificado parcialmente** | A página inicial da URL informada respondeu HTTP 200. Outras rotas não foram verificadas |
| CA16.2 — Autenticação de avaliadores autorizados | **Não avaliado** | Não foram fornecidas credenciais de avaliador para testar autenticação |
| CA16.3 — Funcionalidades previstas para demonstração | **Não avaliado integralmente** | A verificação foi limitada à página inicial; os fluxos de demonstração não foram percorridos |
| CA16.4 — Dados adequados para avaliação | **Não avaliado** | Não foi feita auditoria dos dados disponíveis na instância de produção |
| CA16.5 — Registrar problemas e sugestões recebidos | **Não avaliado** | Não houve sessão de avaliação ou feedback recebido nesta execução |
| CA16.6 — Documentar limitações conhecidas | **Parcial** | Este relatório lista limitações e pendências de teste conhecidas; ainda é necessária validação do protótipo com avaliadores |

#### Limitações conhecidas após esta execução

- O teste de isolamento de registros do GCM, CT-US12-09, ainda não está
  automatizado.
- Os itens CT-REG-01 e CT-REG-03 a CT-REG-07, incluindo as pendências
  históricas da Sprint 2, não foram reexecutados nesta validação.
- A aplicação em produção foi verificada apenas quanto à disponibilidade da
  página inicial; autenticação de avaliadores, fluxos de demonstração e dados
  não foram auditados.
- O pytest continua emitindo aviso de marcador `selenium` não registrado,
  embora os três testes de interface tenham passado.

## Não conformidades encontradas

Não foram confirmadas não conformidades funcionais nos 33 testes executados
para a Sprint 3. As quatro falhas iniciais foram divergências entre assertions
antigas e os nomes/textos atuais da interface; após atualizar as assertions,
todos os testes passaram.

| Teste | Divergência inicial | Resolução |
|---|---|---|
| `test_ca07_2_apresenta_quantidade_de_escolas_com_visitas` | Esperava `escolas_com_visitas`; a view fornece `escolas_visitadas` | Assertion atualizada para o nome atual |
| `test_ca07_7_indicadores_sem_dados_apresentam_zero_ou_mensagem` | Esperava mensagens genéricas de ausência | Assertions atualizadas para as mensagens do dashboard |
| `test_dashboard_exibe_indicadores_e_principais_problematicas` | Esperava o título “Escolas Problemáticas por Tipo” | Assertion atualizada para “Principais Problemáticas” |
| `test_dashboard_sem_dados_exibe_zeros_e_mensagens` | Esperava mensagens antigas para o dashboard vazio | Assertions atualizadas para os textos exibidos atualmente |

### Pendências de cobertura e regressão

- **CT-US12-04/06:** não foram exercitados os limites exatos do período nem um
  conjunto que ultrapasse o limite de paginação.
- **CT-US12-09:** falta testar o isolamento dos registros que um GCM pode
  consultar por equipe/viatura.
- **CT-US13-04/05:** os filtros de escola e categoria foram validados juntos;
  faltam cenários isolados para cada filtro.
- **CT-US14-01:** falta assertion explícita para o total de escolas inativas.
- **CT-REG-01 e CT-REG-03 a CT-REG-07:** não foram reexecutados nesta
  validação. As NC-01 e NC-03 a NC-07 mantêm o último estado histórico
  registrado nas seções das Sprints 1 e 2; não há evidência nesta execução
  para confirmar se ainda se reproduzem.

## BDDs verificados

Não há arquivos Gherkin (`.feature`) no repositório. Os cenários abaixo
resumem em formato **Dado/Quando/Então** os comportamentos funcionais
exercitados pelos testes automatizados.

| Cenário | Dado | Quando | Então | Resultado |
|---|---|---|---|---|
| Consultar relatório de atividades | Usuário autorizado e visitas registradas em escolas/datas distintas | Acessa e filtra o relatório | Vê somente resultados correspondentes, os campos disponíveis e o total filtrado | Aprovado |
| Consultar relatório de problemáticas | Usuário autorizado e registros de categorias/escolas distintas | Filtra e consulta o relatório | Vê registros e totais coerentes; sem correspondência, recebe estado vazio | Aprovado |
| Consultar indicadores gerenciais | Há escolas, visitas e problemáticas, ou não há registros | Abre o dashboard ou seleciona período | Indicadores e gráficos refletem os dados; sem dados, valores são zero | Aprovado |
| Acessar o protótipo publicado | A URL de produção está configurada | É feita uma requisição GET à página inicial | A página inicial responde HTTP 200 | Aprovado parcialmente; só a página inicial foi verificada |

## Testes unitários do back-end

Os testes deste grupo verificam consultas e relacionamentos utilizados pelos
indicadores e relatórios.

### Comando executado

```powershell
python -m pytest --ds=recom.settings -v core\tests\test_unitarios.py
```

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Visão Gerencial | 3 | 3 | 0 |
| **Total** | **3** | **3** | **0** |

## Testes unitários do front-end

Os testes deste grupo usam Selenium e Chrome headless para percorrer a
interface. Embora a organização acadêmica os agrupe como testes de front-end,
tecnicamente também possuem características de testes de integração ponta a
ponta.

### Comando executado

```powershell
python -m pytest --ds=recom.settings -v core\tests\test_frontend.py
```

### Resultado

| Módulo | Executados | Aprovados | Reprovados |
|---|---:|---:|---:|
| Dashboard do Coordenador | 3 | 3 | 0 |
| **Total** | **3** | **3** | **0** |

Os testes precisam de Selenium e Chrome/WebDriver disponíveis. O marcador
`selenium` não está registrado na configuração do pytest, o que gera um aviso
sem impedir a execução.

## Conclusão

Na execução da Sprint 3, os 33 testes funcionais, unitários e de interface do
módulo `core` passaram. As quatro falhas iniciais foram confirmadas como
divergências entre assertions antigas e os nomes/textos atuais da interface,
e não como defeitos funcionais. CA12 e CA13 passaram nos cenários
automatizados; CA14.1 e alguns cenários de filtro e regressão permanecem com
lacunas de cobertura.

O CA15 foi atendido parcialmente: a execução, o registro das falhas e a
reexecução foram concluídos, mas pendências das Sprints 1/2 não foram todas
revalidadas. Para CA16, somente a disponibilidade HTTP da página inicial foi
confirmada. Autenticação de avaliadores, fluxos de demonstração, dados e
feedback ainda precisam de avaliação específica. A aplicação em produção
permaneceu inalterada.
