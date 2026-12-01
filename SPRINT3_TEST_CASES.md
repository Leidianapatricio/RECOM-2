# Sprint 3 — Casos de teste (T71)

## Objetivo

Definir os cenários funcionais para relatórios de atividades (US12), relatório
de problemáticas escolares (US13) e indicadores gerenciais consolidados (US14).
Os casos abaixo descrevem dados, ações e resultados esperados; não representam
resultados de execução.

## Preparação comum

- Criar usuários ativos com os perfis Administrador, Coordenador RECOM, GCM e
  Mediador; concluir o primeiro acesso dos usuários usados nos cenários.
- Criar escolas ativas e inativas em polos diferentes.
- Preparar registros em datas dentro e fora do intervalo consultado, com mais
  de uma categoria de problemática e mais de um tipo de atividade.
- Nas verificações de totais, comparar a tela com os registros persistidos e
  considerar todos os filtros selecionados.

## US12 — Gerar relatórios de atividades

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US12-01 | CA12.1 | Coordenador autenticado; registros de atividades existentes | Abrir o relatório de atividades | Acesso permitido e relatório exibido |
| CT-US12-02 | CA12.1 | Mediador autenticado | Tentar abrir o relatório | Acesso negado, com redirecionamento ou mensagem apropriada |
| CT-US12-03 | CA12.2 | Existirem atividades de tipos diferentes, com datas, escolas/locais e equipes conhecidos | Consultar o relatório | Cada linha apresenta data, escola ou local, equipe e tipo de atividade disponíveis no registro |
| CT-US12-04 | CA12.3 | Atividades em dois períodos distintos | Filtrar por datas inicial e final | São considerados somente registros dentro do intervalo, incluindo as datas limite |
| CT-US12-05 | CA12.3 | Atividades em escolas/locais diferentes | Filtrar por uma escola | São considerados somente registros associados à escola selecionada |
| CT-US12-06 | CA12.4 | Existirem atividades dentro e fora dos filtros | Consultar com filtros | O total exibido corresponde à quantidade de resultados após os filtros, sem depender da paginação |
| CT-US12-07 | CA12.5 | Existirem atividades de várias datas e escolas | Aplicar filtros combinados | Todas as linhas exibidas correspondem a todos os filtros selecionados |
| CT-US12-08 | CA12.6 | Não existir atividade que corresponda ao filtro | Consultar o relatório | A lista fica vazia e o sistema informa que nenhum resultado foi encontrado |
| CT-US12-09 | CA12.1 | GCM escalado em viatura com atividades próprias e atividades de outras equipes | Abrir o relatório de atividades | Acesso permitido somente aos registros autorizados para o GCM |

## US13 — Gerar relatório de problemáticas

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US13-01 | CA13.1 | Administrador, Coordenador ou GCM autenticado | Abrir o relatório de problemáticas | Acesso permitido conforme o perfil autorizado |
| CT-US13-02 | CA13.1 | Mediador autenticado | Tentar abrir o relatório | Acesso negado, com redirecionamento ou mensagem apropriada |
| CT-US13-03 | CA13.2 | Problemáticas com escola, categoria, observação e data de registro | Consultar o relatório | Cada resultado apresenta escola, categoria, descrição e data disponíveis |
| CT-US13-04 | CA13.3 | Problemáticas em escolas diferentes | Filtrar por escola | Permanecem somente registros da escola selecionada |
| CT-US13-05 | CA13.3 | Problemáticas de categorias diferentes | Filtrar por categoria | Permanecem somente registros da categoria selecionada |
| CT-US13-06 | CA13.4 | Existirem registros de pelo menos duas categorias | Consultar o relatório | O total de cada categoria corresponde aos registros retornados e a soma dos totais corresponde ao total geral |
| CT-US13-07 | CA13.5 | Existirem registros dentro e fora dos filtros | Aplicar filtros de escola e categoria | Os registros e os totais por categoria refletem o mesmo conjunto filtrado |
| CT-US13-08 | CA13.6 | Não existir problemática correspondente ao filtro | Consultar o relatório | A lista e os totais ficam vazios/zero e o sistema informa a ausência de registros |

## US14 — Visualização de indicadores consolidados

| ID | Critério | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-US14-01 | CA14.1 | Existirem escolas ativas e inativas | Abrir o dashboard autorizado | O total de escolas corresponde ao cadastro; os indicadores de ativas/inativas respeitam cada situação |
| CT-US14-02 | CA14.2 | Uma escola possuir várias visitas e outra possuir uma visita | Consultar o indicador de escolas visitadas | Cada escola é contada uma única vez, conforme o período selecionado |
| CT-US14-03 | CA14.3 | Existirem visitas em mais de uma data | Consultar o dashboard | O total de visitas corresponde aos registros incluídos no período selecionado |
| CT-US14-04 | CA14.4 | Existirem problemáticas ativas, em acompanhamento e resolvidas | Consultar o dashboard | O total de problemáticas corresponde aos registros existentes |
| CT-US14-05 | CA14.5 | Existirem problemáticas de categorias diferentes | Consultar a distribuição | Os totais por categoria correspondem aos registros e a soma corresponde ao conjunto representado |
| CT-US14-06 | CA14.6 | Existirem visitas dentro e fora de um intervalo conhecido | Selecionar período personalizado | Os indicadores e gráficos relacionados a visitas e cobertura refletem somente o intervalo |
| CT-US14-07 | CA14.7 | Existirem dados suficientes para os gráficos | Comparar gráficos com registros e indicadores | Rótulos e valores correspondem aos agrupamentos; os gráficos não incluem valores alheios aos registros representados |
| CT-US14-08 | CA14.8 | Não existirem registros | Abrir o dashboard sem filtros restritivos | Totais aparecem como zero, percentuais são tratados sem divisão por zero e gráficos mostram estado vazio adequado |
| CT-US14-09 | CA14.9 | Coordenador autenticado; depois repetir com GCM, Mediador, Administrador e usuário anônimo | Acessar o dashboard do Coordenador | Coordenador acessa; demais perfis seguem a regra de autorização e não visualizam indicadores sem permissão; usuário anônimo é encaminhado ao login |

## Regressão de pendências anteriores

| ID | Critério relacionado | Pré-condições e dados | Ação | Resultado esperado |
|---|---|---|---|---|
| CT-REG-01 | CA05.6 / T80 | Coordenador autenticado | Abrir o formulário de visita | Campo de observações complementares está disponível e seu conteúdo pode ser salvo |
| CT-REG-02 | CA07.2 / T81 | Duas escolas distintas visitadas, uma delas com várias visitas | Abrir o dashboard | Indicador conta escolas distintas, sem duplicidade |
| CT-REG-03 | CA08.5 / sprint 2 | Coordenador autenticado | Abrir o formulário de missão | Tipo “Entrada” está disponível entre as opções |
| CT-REG-04 | CA08.3 e CA08.8 / T82 | Plantão válido sem missão | Tentar concluir/disponibilizar o Cartão Programa | A conclusão é bloqueada até haver pelo menos uma missão válida |
| CT-REG-05 | CA09.5 / sprint 2 | Cartões em datas e escolas/locais diferentes | Filtrar por data e escola/local | Somente cartões correspondentes aos filtros são exibidos |
| CT-REG-06 | CA09.7 / T84 | Existirem cartões, mas nenhum corresponder ao filtro | Consultar com filtro sem correspondência | Lista vazia e mensagem de ausência de resultados |
| CT-REG-07 | CA11.2 / T85 | Mediador ativo com credenciais válidas | Autenticar-se e abrir sua área | Login e painel do Mediador carregam sem erro |

## Rastreabilidade

Os cenários CT-US13-06 a CT-US13-08 complementam os testes automatizados do
T65. Os cenários de cálculos, período e permissões da US14 complementam os
testes automatizados do T70. Na inspeção do histórico atual, não localizei
filtro por escola; CT-US12-05 registra essa verificação de CA12.3 e deve
confirmar que o filtro existe e restringe os resultados.
