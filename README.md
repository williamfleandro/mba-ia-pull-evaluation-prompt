Pull, Otimização e Avaliação de Prompts com LangChain e LangSmith
Visão Geral
Este projeto implementa um fluxo completo de engenharia de prompts utilizando LangChain, LangSmith e Google Gemini.
O objetivo foi partir de um prompt inicial de baixa qualidade, realizar o pull a partir do LangSmith Prompt Hub, refatorá-lo com técnicas avançadas de Prompt Engineering, publicar uma nova versão otimizada e executar uma avaliação automatizada sobre um dataset com 15 exemplos.
A versão final do prompt foi aprovada com todas as métricas acima do limite mínimo de `0.8`.
---
Objetivos do Projeto
O projeto contempla as seguintes etapas:
Fazer pull do prompt inicial no LangSmith Prompt Hub.
Salvar o prompt localmente em formato YAML.
Criar uma versão otimizada do prompt.
Aplicar técnicas avançadas de Prompt Engineering.
Publicar as versões no LangSmith.
Avaliar o prompt sobre um dataset com 15 exemplos.
Validar a qualidade com métricas customizadas.
Iterar até que todas as métricas fossem maiores ou iguais a `0.8`.
Implementar testes automatizados com `pytest`.
Registrar as evidências e resultados finais.
---
Tecnologias Utilizadas
Python 3.11
LangChain
LangSmith
Google Gemini
PyYAML
python-dotenv
pytest
Git e GitHub
---
Arquitetura da Solução
```text
Prompt inicial no LangSmith Hub
            |
            v
src/pull_prompts.py
            |
            v
prompts/bug_to_user_story_v1.yml
            |
            v
Refatoração e otimização
            |
            v
prompts/bug_to_user_story_v2.yml
            |
            v
src/push_prompts.py
            |
            v
LangSmith Prompt Hub
            |
            v
src/evaluate.py
            |
            v
Dataset com 15 exemplos
            |
            v
Métricas de avaliação
            |
            v
Helpfulness, Correctness, F1-Score,
Clarity e Precision
```
---
Estrutura do Projeto
```text
mba-ia-pull-evaluation-prompt/
├── .env.example
├── README.md
├── requirements.txt
│
├── datasets/
│   └── bug_to_user_story.jsonl
│
├── docs/
│   └── images/
│       ├── 01-dataset-15-exemplos.png
│       ├── 02-avaliacao-final-aprovada.png
│       ├── 03-tracing-exemplo-1.png
│       ├── 03-tracing-exemplo-2.png
│       ├── 03-tracing-exemplo-3.png
│       ├── 03-tracing-exemplo-4.png
│       └── 06-prompt-v2-publico.png
│
├── prompts/
│   ├── bug_to_user_story_v1.yml
│   └── bug_to_user_story_v2.yml
│
├── src/
│   ├── evaluate.py
│   ├── metrics.py
│   ├── pull_prompts.py
│   ├── push_prompts.py
│   └── utils.py
│
└── tests/
    └── test_prompts.py
```
---
Técnicas Aplicadas — Fase 2
1. Few-shot Learning
A técnica de Few-shot Learning foi aplicada por meio de exemplos completos de entrada e saída incluídos no `system_prompt`.
Os exemplos mostram ao modelo:
como identificar a persona;
como escrever a User Story;
como organizar os critérios de aceitação;
como preservar informações técnicas;
como estruturar respostas em Markdown.
Exemplo prático
```text
Entrada:
O botão Salvar não funciona no navegador Safari.

Saída esperada:
Uma User Story estruturada contendo título, persona,
benefício, critérios de aceitação e contexto técnico.
```
Essa técnica foi escolhida porque reduz ambiguidades e fornece ao modelo um padrão concreto de resposta.
---
2. Role Prompting
Foi definida a seguinte persona:
```text
Você é um Product Manager sênior especializado em análise de bugs,
levantamento de requisitos e escrita de User Stories.
```
O Role Prompting ajuda o modelo a responder com a perspectiva de um profissional de produto, priorizando:
valor para o usuário;
clareza funcional;
critérios verificáveis;
impacto no negócio;
consistência com práticas ágeis.
---
3. Skeleton of Thought
A resposta foi organizada em uma estrutura obrigatória:
```text
Título
User Story
Contexto do Bug
Critérios de Aceitação
Contexto Técnico
Informações Ausentes
```
Essa estrutura funciona como um esqueleto para orientar a construção da resposta e evitar omissões importantes.
O modelo analisa o problema internamente, mas apresenta somente a resposta final organizada.
---
4. Inferência Funcional Controlada
A versão otimizada permite inferências mínimas quando o comportamento esperado está fortemente implícito.
Exemplos:
um botão de adicionar ao carrinho deve adicionar o produto;
uma contagem deve corresponder aos registros reais;
um pagamento aprovado deve atualizar o status do pedido;
uma entrada inválida deve impedir o prosseguimento.
Ao mesmo tempo, o prompt proíbe a invenção de:
tecnologias;
integrações;
valores;
prazos;
causas técnicas;
regras de negócio não informadas.
Essa técnica foi aplicada para melhorar o recall sem comprometer a precisão.
---
5. Complexidade Adaptativa
O prompt diferencia relatos simples, médios e complexos.
Para bugs simples, a resposta é mais direta.
Para bugs complexos, a resposta preserva:
endpoints;
códigos HTTP;
logs;
valores;
tempos;
impactos;
múltiplas categorias de problema.
Isso ajudou a melhorar o equilíbrio entre clareza, completude e precisão.
---
Processo de Otimização
Prompt Inicial — v1
O prompt inicial possuía poucas instruções, não tinha estrutura robusta, não apresentava exemplos Few-shot e não tratava adequadamente cenários incompletos ou bugs complexos.
A versão inicial foi salva em:
```text
prompts/bug_to_user_story_v1.yml
```
---
Prompt Otimizado — v2
A versão otimizada foi criada em:
```text
prompts/bug_to_user_story_v2.yml
```
As principais melhorias foram:
definição de persona;
regras obrigatórias;
estrutura padronizada;
exemplos Few-shot;
critérios de aceitação no padrão Dado/Quando/Então;
tratamento de casos incompletos;
preservação de dados técnicos;
inferência funcional controlada;
adaptação à complexidade do relato;
separação entre `system_prompt` e `user_prompt`.
---
Evolução das Avaliações
Iteração	Helpfulness	Correctness	F1-Score	Clarity	Precision	Média	Status
Iteração 1	0.92	0.84	0.74	0.91	0.93	0.8674	Reprovada
Iteração 2	0.94	0.87	~0.80	0.92	0.95	0.8953	Reprovada
Iteração intermediária	0.95	0.87	0.79	0.95	0.94	0.8983	Reprovada
Iteração final	0.95	0.88	0.81	0.94	0.96	0.9074	Aprovada
> Na segunda iteração, o F1 foi exibido como `0.80`, mas o valor interno ainda estava ligeiramente abaixo do limite mínimo.
---
Resultados Finais
A versão final `bug_to_user_story_v2` atingiu todas as métricas mínimas exigidas.
Métrica	Resultado	Meta	Status
Helpfulness	0.95	0.80	Aprovada
Correctness	0.88	0.80	Aprovada
F1-Score	0.81	0.80	Aprovada
Clarity	0.94	0.80	Aprovada
Precision	0.96	0.80	Aprovada
Média geral	0.9074	0.80	Aprovada
```text
STATUS FINAL: APROVADO
Todas as métricas atingiram valor igual ou superior a 0.8.
```
O processo finalizou com:
```text
Prompts avaliados: 1
Aprovados: 1
Reprovados: 0
Exit code: 0
```
---
Evidências
Dataset com 15 exemplos
O dataset utilizado na avaliação contém 15 relatos de bugs, distribuídos entre cenários simples, médios e complexos.
![Dataset com 15 exemplos](docs/images/01-dataset-15-exemplos.png)
---
Avaliação Final Aprovada
A execução final atingiu todas as métricas acima do limite mínimo.
![Avaliação final aprovada](docs/images/02-avaliacao-final-aprovada.png)
---
Tracing no LangSmith
O LangSmith foi utilizado para acompanhar:
entrada enviada ao modelo;
resposta gerada;
execução das métricas;
tempo de resposta;
tokens processados;
custo estimado;
resultado de cada avaliador.
Visão geral dos traces
![Tracing geral](docs/images/03-tracing-exemplo-1.png)
Avaliação de F1-Score
![Tracing F1](docs/images/03-tracing-exemplo-2.png)
Avaliação de Clarity
![Tracing Clarity](docs/images/03-tracing-exemplo-3.png)
Avaliação de Precision
![Tracing Precision](docs/images/03-tracing-exemplo-4.png)
---
Prompt v2 Público
O prompt otimizado foi publicado no LangSmith Prompt Hub com tags, histórico de commits e visibilidade pública.
![Prompt v2 público](docs/images/06-prompt-v2-publico.png)
---
Testes Automatizados
Foram implementados seis testes obrigatórios:
```text
test_prompt_has_system_prompt
test_prompt_has_role_definition
test_prompt_mentions_format
test_prompt_has_few_shot_examples
test_prompt_no_todos
test_minimum_techniques
```
Resultado final:
```text
6 passed
```
Execução:
```bash
python -m pytest tests/test_prompts.py -v
```
---
Como Executar
Pré-requisitos
Python 3.9 ou superior
Conta no LangSmith
API Key do LangSmith
API Key do Google Gemini ou OpenAI
Git
---
1. Clonar o repositório
```bash
git clone https://github.com/williamfleandro/mba-ia-pull-evaluation-prompt.git
cd mba-ia-pull-evaluation-prompt
```
---
2. Criar o ambiente virtual
Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
Linux ou macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```
---
3. Instalar as dependências
```bash
pip install -r requirements.txt
```
---
4. Configurar o arquivo `.env`
Crie o arquivo `.env` com base em `.env.example`.
Exemplo utilizando Gemini:
```env
LANGSMITH_API_KEY=sua_chave_langsmith
LANGSMITH_PROJECT=mba-ia-pull-evaluation-prompt
USERNAME_LANGSMITH_HUB=teste-configuracao-hub

LLM_PROVIDER=google
LLM_MODEL=gemini-2.5-flash
EVAL_MODEL=gemini-2.5-flash

GOOGLE_API_KEY=sua_chave_google
```
Nunca publique suas chaves no GitHub.
---
5. Fazer pull do prompt inicial
```bash
python src/pull_prompts.py
```
O prompt será salvo em:
```text
prompts/bug_to_user_story_v1.yml
```
---
6. Executar os testes
```bash
python -m pytest tests/test_prompts.py -v
```
Resultado esperado:
```text
6 passed
```
---
7. Publicar os prompts
```bash
python src/push_prompts.py
```
Os prompts são publicados nos seguintes identificadores:
```text
teste-configuracao-hub/bug_to_user_story_v1
teste-configuracao-hub/bug_to_user_story_v2
```
Quando um prompt não tiver alterações, o LangSmith pode retornar:
```text
409 Nothing to commit
```
Esse retorno significa apenas que não existe uma nova versão para publicar.
---
8. Executar a avaliação
```bash
python src/evaluate.py
```
Depois, confira o código de saída.
Windows PowerShell
```powershell
$LASTEXITCODE
```
Resultado esperado:
```text
0
```
---
Links Públicos
Repositório GitHub
```text
https://github.com/williamfleandro/mba-ia-pull-evaluation-prompt
```
Prompt v2 no LangSmith
```text
https://smith.langchain.com/prompts/bug_to_user_story_v2/ef3f1a52?organizationId=2040114c-e830-4baf-baf0-6702b5997919
```
Projeto no LangSmith
```text
https://smith.langchain.com/projects/mba-ia-pull-evaluation-prompt
```
> Dependendo das permissões do workspace, alguns links do LangSmith podem exigir autenticação. As evidências também estão disponíveis na pasta `docs/images`.
---
Conclusão
O projeto demonstrou um ciclo completo de Prompt Engineering:
```text
Pull → análise → refatoração → testes → push → avaliação → iteração
```
A aplicação combinada de Few-shot Learning, Role Prompting, Skeleton of Thought, inferência funcional controlada e adaptação por complexidade permitiu elevar a qualidade do prompt até atingir aprovação em todas as métricas.
O resultado final obteve média geral de `0.9074`, com todas as métricas acima de `0.8`, validando a efetividade da versão otimizada.