# 🚀 OpenProductReady

> **Transformando ideias vagas em itens de backlog prontos para desenvolvimento.**

O **OpenProductReady** é um projeto open-source que fornece templates de prompts, scripts de automação e guias de refinamento para Product Owners e Product Managers usarem IA como braço direito no dia a dia.

O foco é o **DoR (Definition of Ready)** — garantir que nenhum "lixo" chegue à Sprint.

---

## ✨ Novidades da v2

| Funcionalidade | v1 | v2 |
|----------------|----|----|
| Templates de prompts | ✅ Manual | ✅ Automático via script |
| Modelos de IA | Apenas Ollama | Ollama + Claude + GPT + Copilot |
| Geração de histórias | Copiar/colar no chat | Script `product_catalyst_auto.py` |
| Salvamento | Manual | Automático em `stories/` |
| Integração Jira | Script separado | Automática no script principal |
| Timeout Ollama | 180s (falhava) | Sem limite |
| Qualidade com Llama 3.2 | Prompt grande/lento | Prompt otimizado e rápido |

---

## 📦 O que está incluso

| Pasta | Conteúdo |
|-------|----------|
| `prompts/` | Templates de prompts para diferentes tipos de histórias |
| `scripts/` | Scripts de integração com Jira, Azure DevOps e GitHub |
| `docs/` | Guia de refinamento e boas práticas |
| `templates/` | Templates de User Story, Critérios de Aceite e Análise de Risco |
| `.vscode/` | Snippets e Skills para VS Code |
| `.continue/` | Configuração da extensão Continue |
| `prompts-runner/` | Prompts para extensão Prompt Runner |
| `vscode-extension/` | Código fonte da extensão VS Code (futuro) |
| `stories/` | Histórias refinadas salvas automaticamente |

---

## 🚀 Como usar (Automático - Recomendado)

### 1. Instale as dependências

```bash
pip install requests python-dotenv
```

### 2. Configure o `.env`

Crie um arquivo `.env` na raiz:

```env
# Ollama (Local - 100% offline)
OLLAMA_URL=http://localhost:11434

# Claude (Anthropic) - https://console.anthropic.com/
ANTHROPIC_API_KEY=sk-ant-api03-...

# GPT (OpenAI) - https://platform.openai.com/
OPENAI_API_KEY=sk-...

# Jira - https://id.atlassian.com/manage-profile/security/api-tokens
JIRA_URL=https://seu-dominio.atlassian.net
JIRA_EMAIL=seu-email@exemplo.com
JIRA_API_TOKEN=seu-token-api
```

### 3. Execute o script principal

```bash
# Com Ollama (Llama local - 100% offline)
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório Cadastro de clientes" --model ollama --project SCRUM

# Com Claude (melhor qualidade)
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório Cadastro de clientes" --model claude --project SCRUM

# Com GPT-4o
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório Cadastro de clientes" --model gpt --project SCRUM

# Apenas gerar .md (sem Jira)
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório Cadastro de clientes" --model ollama --no-jira

# Simular sem criar no Jira (dry-run)
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório Cadastro de clientes" --model ollama --project SCRUM --dry-run
```

### 4. O que acontece automaticamente

1. ✅ Detecta o tipo de história (frontend, api, bug, migration, spike)
2. ✅ Carrega o template correto da pasta `prompts/`
3. ✅ Envia para o modelo de IA escolhido
4. ✅ Salva o resultado em `.md` na pasta `stories/`
5. ✅ Cria a issue no Jira com título e descrição corretos

---

## 🖥️ Como usar no VS Code

### Opção 1: Continue Extension (Recomendado)

1. Instale a extensão **Continue** no VS Code
2. Copie `.continue/config.json` para:
   - **Windows**: `%USERPROFILE%\.continue\config.json`
   - **Mac/Linux**: `~/.continue/config.json`
3. Certifique-se de que o Ollama está rodando: `ollama run llama3.2`
4. No chat do Continue, selecione o modelo desejado
5. Use os comandos slash:
   - `/refinar-historia` — Refina uma história completa
   - `/gerar-gherkin` — Gera apenas critérios de aceite
   - `/simular-stakeholder` — Simula perguntas difíceis

### Opção 2: VS Code Skills (Copilot/Claude)

A pasta `.vscode/skills/` contém a skill do Product Catalyst para uso nativo no VS Code.

### Opção 3: Prompt Runner Extension

1. Instale a extensão **Prompt Runner**
2. Os prompts estão em `prompts-runner/`
3. Clique com o botão direito em qualquer prompt e selecione "Run Prompt"

---

## 🦙 100% Offline com Llama (Ollama)

Não quer depender de APIs pagas? Use o **Llama** localmente via Ollama:

```bash
# Instale o Ollama: https://ollama.com/download
# Baixe o Llama
ollama pull llama3.2

# Rode interativamente
python scripts/ollama_integration.py --interactive
```

- ✅ Gratuito para sempre
- ✅ Funciona offline
- ✅ Dados 100% privados
- ✅ Sem limites de uso

Veja o guia completo em `docs/ollama_setup.md`.

---

## 🧠 O "Cérebro" do Agente

O agente segue o framework **I.N.V.E.S.T.** e entrega:

1. **User Story estruturada** (formato padrão)
2. **Critérios de Aceite** (formato BDD/Gherkin)
3. **Regras de Negócio** (exceções e edge cases)
4. **Métricas de Sucesso** (KPIs)
5. **Prioridade sugerida** (MoSCoW)
6. **Risks & Dependencies** (o que pode dar errado)

---

## 🤝 Contribua

Quer adicionar um novo template de prompt ou um script de integração? Abra um PR!

---

## 📄 Licença

MIT License — use, modifique e distribua à vontade.

**Feito com ❤️ para a comunidade ágil.**
