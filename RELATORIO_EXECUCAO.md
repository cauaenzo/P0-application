# Relatório de Execução — P0: Note Organizer

## 1. Evolução por nível

### P0 — Básico

**Status: Concluído.**

Foi desenvolvida uma aplicação Python que recebe anotações pelo terminal e utiliza um modelo de linguagem para organizá-las em título, resumo, pontos importantes e ações.

A versão inicial implementou a integração com a NVIDIA NIM, configuração por variáveis de ambiente, organização modular do código e testes da funcionalidade principal.

### P0 — Intermediário

**Status: Implementação concluída.**

A versão Intermediária ampliou a estrutura inicial com:

- Módulo específico para carregamento e validação das configurações.
- Validação da credencial, endereço da API e identificação do modelo.
- Separação da preparação da requisição e interpretação da resposta.
- Tratamento de erros HTTP, conexão e timeout.
- Identificação de respostas vazias ou inesperadas.
- Ampliação da suíte de testes de 2 para 22 testes automatizados.

### P0 — Avançado

**Status: Implementação concluída.**

A versão Avançada acrescentou recursos de configuração, observabilidade e proteção de informações durante a execução:

- Externalização dos parâmetros de geração do modelo por variáveis de ambiente.
- Configuração do limite máximo de tokens (`LLM_MAX_TOKENS`).
- Configuração da temperatura de geração (`LLM_TEMPERATURE`).
- Configuração do tempo limite das requisições (`LLM_TIMEOUT`).
- Validação dos valores configurados, incluindo limites numéricos e rejeição de valores inválidos.
- Implementação de registros de execução utilizando o módulo `logging` da biblioteca padrão do Python.
- Registro de inicialização, conclusão, entradas vazias e falhas da aplicação.
- Registro do envio e da conclusão das requisições ao serviço de LLM.
- Proteção dos registros contra exposição de credenciais, anotações, prompts, respostas e mensagens potencialmente sensíveis.
- Ampliação da suíte de testes de 22 para 30 testes automatizados.
- Validação da instalação e execução em um ambiente virtual independente.

## 2. Decisões principais

### 2.1. Integração direta com a NVIDIA NIM

- **Decisão:** utilizar `requests` para realizar requisições HTTP.
- **Alternativa:** utilizar frameworks de agentes ou bibliotecas de abstração de LLM.
- **Justificativa:** manter o fluxo de comunicação explícito e evitar dependências desnecessárias.

### 2.2. Interface de terminal

- **Decisão:** utilizar o terminal como interface de entrada e saída.
- **Alternativa:** desenvolver uma interface gráfica ou aplicação web.
- **Justificativa:** concentrar o desenvolvimento na integração com o modelo e na organização das anotações.

### 2.3. Configuração por variáveis de ambiente

- **Decisão:** utilizar `.env` para armazenar credenciais e parâmetros de acesso.
- **Alternativa:** definir configurações diretamente no código.
- **Justificativa:** separar configurações do código-fonte e reduzir o risco de exposição de credenciais.

Na versão Avançada, essa abordagem também passou a permitir a alteração dos parâmetros de geração e do timeout sem modificar a implementação principal.

### 2.4. Separação de responsabilidades

- **Decisão:** distribuir as funcionalidades entre módulos específicos.
- **Alternativa:** concentrar a implementação em um único arquivo.
- **Justificativa:** facilitar manutenção, testes e identificação de falhas.

### 2.5. Testes automatizados com simulação

- **Decisão:** utilizar `unittest` e `unittest.mock` para verificar o comportamento da aplicação.
- **Alternativa:** depender exclusivamente de chamadas reais à API.
- **Justificativa:** permitir testes determinísticos sem depender de conexão, disponibilidade do serviço ou credenciais válidas.

### 2.6. Registros de execução

- **Decisão:** utilizar o módulo `logging` da biblioteca padrão do Python.
- **Alternativa:** utilizar apenas mensagens de saída no terminal ou bibliotecas externas de logging.
- **Justificativa:** registrar eventos importantes da execução sem adicionar dependências e sem armazenar informações sensíveis.

Os registros incluem informações sobre o fluxo de execução e o tipo de erro ocorrido, evitando registrar o conteúdo das anotações, credenciais, prompts ou respostas do modelo.

## 3. Testes e resultados

Os testes automatizados utilizam simulações para verificar o comportamento da aplicação sem realizar chamadas reais à NVIDIA NIM.

A suíte atual possui **30 testes automatizados**, distribuídos entre os seguintes módulos:

| Módulo | Quantidade | Responsabilidade |
| :---- | :--------: | :--------------- |
| `test_config.py` | 8 | Carregamento e validação das configurações |
| `test_llm_client.py` | 12 | Preparação de requisições, respostas e tratamento de falhas do serviço |
| `test_logging.py` | 4 | Verificação dos registros de execução e proteção de informações sensíveis |
| `test_main.py` | 4 | Comportamento da aplicação durante a execução |
| `test_organizer.py` | 2 | Organização das anotações |
| **Total** | **30** | |

### 3.1. Principais cenários verificados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
| :---- | :------------------ | :----------------- | :--------------- |
| Organização de anotação | Texto válido | Encaminhamento ao cliente de LLM | Aprovado |
| Entrada vazia | Texto composto por espaços | Rejeição da entrada | Aprovado |
| Configuração válida | Variáveis preenchidas corretamente | Carregamento da configuração | Aprovado |
| Credencial ausente | `LLM_API_KEY` não configurada | Erro de configuração | Aprovado |
| Modelo ausente | `LLM_MODEL` não configurada | Erro de configuração | Aprovado |
| Endereço inválido | URL em formato incorreto | Erro de configuração | Aprovado |
| Limite de tokens | Valores válidos e inválidos | Validação do parâmetro | Aprovado |
| Temperatura | Valores válidos, inválidos e não finitos | Validação do parâmetro | Aprovado |
| Timeout | Valores positivos e inválidos | Validação do parâmetro | Aprovado |
| Credencial inválida | Resposta HTTP 401 | Mensagem de erro de autenticação | Aprovado |
| Falta de autorização | Resposta HTTP 403 | Mensagem de erro de autorização | Aprovado |
| Modelo ou endpoint não encontrado | Resposta HTTP 404 | Mensagem de erro correspondente | Aprovado |
| Limite de requisições | Resposta HTTP 429 | Mensagem de limite atingido | Aprovado |
| Indisponibilidade do serviço | Resposta HTTP 5xx | Mensagem de indisponibilidade | Aprovado |
| Falha de conexão | Exceção de conexão simulada | Mensagem de falha de conexão | Aprovado |
| Timeout | Tempo limite simulado | Mensagem de timeout | Aprovado |
| Resposta inválida | JSON ou estrutura inesperada | Rejeição da resposta | Aprovado |
| Resposta vazia | Conteúdo sem texto | Rejeição da resposta | Aprovado |
| Registro de execução | Inicialização e conclusão | Registro dos eventos esperados | Aprovado |
| Registro de falhas | Exceções durante a execução | Registro do tipo de erro | Aprovado |
| Proteção de informações | Mensagem de erro com conteúdo sensível | Ausência do conteúdo sensível nos logs | Aprovado |

**Resultado da última execução automatizada:**

```text
test_config.py:      Ran 8 tests — OK
test_llm_client.py:  Ran 12 tests — OK
test_logging.py:     Ran 4 tests — OK
test_main.py:        Ran 4 tests — OK
test_organizer.py:   Ran 2 tests — OK

Ran 30 tests in 0.038s

OK
```

Os 30 testes foram aprovados. Os cenários de comunicação e falha do serviço externo foram verificados por simulação.

Na versão Básica, também foi realizada uma validação manual da integração real com a NVIDIA NIM, utilizando credenciais e modelo configurados. Essa validação confirmou o fluxo de comunicação naquela etapa, mas não representa a execução real de todos os cenários de falha das versões posteriores.

### 3.2. Validação em ambiente limpo

**Status: Concluída.**

A validação foi realizada em um novo ambiente virtual `.venv`, independente do ambiente utilizado durante o desenvolvimento.

**Ambiente utilizado:**

| Componente | Versão ou configuração |
| :---- | :---- |
| Sistema operacional | Windows |
| Python | 3.14.5 |
| pip | 26.1.1 |
| Ambiente virtual | `.venv` |
| Pacote do projeto | `note-organizer` 0.1.0 |
| Instalação | Modo editável (`pip install -e .`) |

**Procedimentos executados:**

1. Criação de um novo ambiente virtual com Python 3.14.
2. Instalação das dependências por meio de `requirements.txt`.
3. Instalação do projeto utilizando as configurações de `pyproject.toml`.
4. Execução da suíte completa de testes automatizados.
5. Verificação da consistência das dependências com `pip check`.
6. Verificação dos metadados e da instalação do pacote com `pip show note-organizer`.

**Resultados obtidos:**

| Verificação | Resultado |
| :---- | :---- |
| Criação do ambiente virtual | Aprovado |
| Instalação das dependências | Aprovado |
| Instalação do projeto | Aprovado |
| Execução dos testes automatizados | 30 testes aprovados |
| Consistência das dependências | Nenhum conflito encontrado |
| Identificação do pacote instalado | Aprovado |

A execução de `python -m unittest discover -s tests -v` resultou em:

```text
Ran 30 tests in 0.038s

OK
```

O comando `python -m pip check` retornou:

```text
No broken requirements found.
```

O comando `python -m pip show note-organizer` confirmou a instalação do pacote `note-organizer`, versão `0.1.0`, em modo editável, apontando para o diretório do projeto.

**Conclusão:** a instalação e os testes automatizados foram reproduzidos com sucesso em um ambiente virtual independente, seguindo as instruções de instalação do projeto. Não foram identificados problemas durante essa validação.

## 4. Falhas e limitações

Durante a validação manual da versão Básica, uma expressão genérica como "vamos lá" foi interpretada pelo modelo como uma possível ação, embora não representasse necessariamente uma tarefa concreta.

O comportamento foi identificado pela análise da resposta produzida durante a execução. Como tentativa de mitigação, as instruções do prompt foram ajustadas para orientar o modelo a preservar o significado original da anotação e evitar a criação de informações não mencionadas.

Apesar desse ajuste, a interpretação ainda pode apresentar inconsistências. As versões posteriores aprimoraram o tratamento de falhas técnicas e a configuração da comunicação com o modelo, mas não implementaram uma etapa independente de validação semântica das respostas. Por isso, a limitação permanece.

## 5. Histórico de implementação

A evolução do projeto foi organizada em commits incrementais, agrupando alterações por funcionalidade.

Na etapa Avançada, destacam-se:

- `b27cec8` — `feat: make generation parameters configurable`: externalização e validação dos parâmetros de geração do modelo.
- `0131d92` — `feat: add application execution logging`: implementação dos registros de execução e dos testes relacionados à proteção de informações sensíveis.

Esses commits representam alterações específicas e verificáveis no histórico do Git, mantendo a evolução do projeto organizada.

## 6. Uso de IA no desenvolvimento

### ChatGPT

- **Ferramenta utilizada:** ChatGPT.
- **Tarefas delegadas:** apoio ao planejamento, análise de decisões técnicas, estruturação do código, revisão de testes e documentação.
- **Resultado aproveitado:** orientações para separação de responsabilidades, validação de configurações, tratamento de exceções, implementação de logging e ampliação da cobertura de testes.
- **Correções realizadas:** as sugestões foram avaliadas, adaptadas e revisadas conforme a implementação e os requisitos do projeto.
- **Verificação:** execução local da aplicação e dos testes automatizados.

### NVIDIA NIM

Utilizada como serviço externo de inferência para processar as anotações. Sua utilização como componente da aplicação é distinta do uso do ChatGPT como ferramenta de apoio ao desenvolvimento.

## 7. Reflexão final

O principal aprendizado foi compreender que integrar um modelo de linguagem a uma aplicação exige não apenas preparar e enviar requisições, mas também validar configurações, tratar falhas, registrar eventos relevantes e avaliar as respostas produzidas.

A competência mais desenvolvida foi a organização e estruturação de aplicações Python, especialmente na separação de responsabilidades, tratamento de exceções, configuração externa e implementação de testes automatizados.

A etapa Avançada também reforçou a importância de desenvolver aplicações mais configuráveis e observáveis, sem comprometer a proteção de informações sensíveis.

Como aspectos a aprimorar, destacam-se a necessidade de desenvolver mecanismos de validação semântica para avaliar a consistência das respostas geradas pelo modelo e de continuar aprimorando a documentação e a reprodutibilidade do projeto.
