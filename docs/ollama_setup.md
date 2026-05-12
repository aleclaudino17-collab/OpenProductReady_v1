# 🦙 Guia: Usando Llama (Ollama) com OpenProductReady v2

> **100% gratuito, 100% privado, 100% offline.** Seus dados nunca saem do seu computador.

---

## O que é o Ollama?

Ollama é uma ferramenta que permite rodar modelos de IA (como Llama, Mistral, etc.) **diretamente no seu computador**, sem depender da internet ou pagar por APIs.

---

## 📥 Instalação

### Passo 1: Baixar o Ollama

Va em: **https://ollama.com/download**

Baixe para:
- Windows
- macOS
- Linux

### Passo 2: Instalar

**Windows/macOS:** Execute o instalador.

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Passo 3: Verificar instalação

Abra o terminal e digite:
```bash
ollama --version
```

Deve aparecer a versão instalada.

---

## 🤖 Baixando o Llama

O Llama é o modelo de IA da Meta, open-source e gratuito.

### Opção recomendada: Llama 3.2 (leve e rápido)

```bash
ollama pull llama3.2
```

### Opção mais capaz: Llama 3.3

```bash
ollama pull llama3.3
```

### Ver modelos disponíveis

```bash
ollama list
```

---

## 🚀 Rodando o Product Catalyst com Llama

### Modo 1: Script Principal (Recomendado)

```bash
# Entre na pasta do projeto
cd OpenProductReady_v2

# Execute com Ollama
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório" --model ollama --project PROJ

# Ou com modelo específico
python scripts/product_catalyst_auto.py --idea "Criação de botão relatório" --model ollama --ollama-model llama3.3 --project PROJ
```

### Modo 2: Continue Extension (no VS Code)

1. Instale a extensão **Continue** no VS Code
2. A configuração está em `.continue/config.json`
3. Certifique-se de que o Ollama está rodando:
   ```bash
   ollama run llama3.2
   ```
4. No chat do Continue, selecione "Llama 3.2 (Local)"
5. Use `/refinar-historia` e descreva sua ideia

### Modo 3: Script Python Interativo (Legacy)

```bash
# Entre na pasta scripts
cd scripts

# Modo interativo (conversação contínua)
python ollama_integration.py --interactive --model llama3.2

# Ou com arquivo
python ollama_integration.py --file ../stories/minha_ideia.md --model llama3.2
```

---

## ⚡ Performance

| Hardware | Modelo recomendado | Velocidade |
|----------|-------------------|------------|
| PC modesto (8GB RAM) | Llama 3.2 (3B) | Rápido |
| PC bom (16GB RAM) | Llama 3.3 (8B) | Muito bom |
| PC potente (32GB+ RAM) | Llama 3.3 (70B) | Excelente |

> **Dica:** Comece com o Llama 3.2. Ele é leve, rápido e surpreendentemente capaz para refinamento de backlog.

---

## 🔒 Privacidade

Com o Ollama + Llama:
- ✅ Seus dados NUNCA saem do computador
- ✅ Não precisa de internet após baixar o modelo
- ✅ Não há limites de mensagens
- ✅ Não há custos por uso
- ✅ Totalmente offline

---

## 🆘 Troubleshooting

| Problema | Solução |
|----------|---------|
| "Ollama not found" | Verifique se instalou corretamente. Reinicie o terminal. |
| "Connection refused" | Ollama não está rodando. Execute `ollama run llama3.2` |
| Respostas muito lentas | Use um modelo menor (llama3.2 em vez de llama3.3) |
| Erro de memória | Feche outros programas ou use modelo menor |
| Continue não conecta | Verifique se URL está `http://localhost:11434` |
| Script não acha templates | Certifique-se de que a pasta `prompts/` está na raiz do projeto |

---

## 🎯 Resumo

```
1. Instale Ollama: https://ollama.com/download
2. Baixe Llama: ollama pull llama3.2
3. Inicie: ollama run llama3.2
4. Use o script principal: python scripts/product_catalyst_auto.py --idea "..." --model ollama
5. Seus dados ficam 100% no seu PC
```

---

Bora refinar offline? 🦙🚀
