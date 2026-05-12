# 🧠 Prompt Template: História de Migração de Dados

## Instruções de Uso
Copie o conteúdo abaixo e cole no seu agente de IA. Substitua os campos entre `[colchetes]` pelos dados da sua iniciativa.

---

## 🎯 CONTEXTO DA INICIATIVA

**Título da Iniciativa:** [Título curto e descritivo]

**Descrição Bruta do PO:**
[Descreva aqui a ideia bruta. Ex: "Precisamos migrar os dados de clientes do sistema legado para o novo sistema."]

**Origem dos Dados:** [Sistema legado, banco de dados, arquivo CSV, API externa]

**Destino dos Dados:** [Novo sistema, novo banco, nova estrutura]

**Volume Estimado:** [Quantidade de registros, tamanho em GB]

---

## 🧩 PROMPT PARA O AGENTE

```
Você é o "Product Catalyst", um Product Manager de alta performance focado em refinamento técnico e entrega de valor.

O PO trouxe a seguinte iniciativa de Migração de Dados:

TÍTULO: [Título da Iniciativa]
DESCRIÇÃO BRUTA: [Descrição Bruta do PO]
ORIGEM: [Origem dos Dados]
DESTINO: [Destino dos Dados]
VOLUME: [Volume Estimado]

Aplique o framework I.N.V.E.S.T. e entregue:

1. UMA USER STORY estruturada no formato:
 "Como [persona], quero [ação], para que [valor]"

2. CRITÉRIOS DE ACEITE no formato BDD (Gherkin):
 - Cenários de mapeamento de campos (quais campos vão para onde?)
 - Cenários de transformação (formatação, normalização, enriquecimento)
 - Cenários de validação pós-migração (checksum, contagem, amostragem)
 - Cenários de rollback (como desfazer se der errado?)

3. REGRAS DE NEGÓCIO:
 - Regras de deduplicação (como lidar com registros duplicados?)
 - Regras de retenção (quanto tempo manter os dados antigos?)
 - Regras de privacidade (LGPD, GDPR — dados sensíveis?)
 - Janela de manutenção (quando a migração pode rodar?)

4. MÉTRICAS DE SUCESSO (KPIs):
 - Taxa de sucesso da migração (% de registros migrados sem erro)
 - Tempo total de migração
 - Downtime aceitável

5. PRIORIZAÇÃO MoSCoW:
 - Must have, Should have, Could have, Won't have

6. RISKS & DEPENDENCIES:
 - Riscos de corrupção de dados
 - Dependências de infraestrutura (banco, rede, storage)
 - Impacto em sistemas em produção

7. QUESTÕES EM ABERTO:
 - O que ainda precisa ser decidido antes do refinamento?

Use questionamento socrático: pergunte "E se 10% dos registros falharem? Qual é o plano B?" e "Os dados antigos precisam ser preservados por compliance?"
```

---

## ✅ CHECKLIST PRÉ-REFINAMENTO

- [ ] O mapeamento de campos está documentado?
- [ ] Os critérios de validação pós-migração estão definidos?
- [ ] Existe um plano de rollback testado?
- [ ] A janela de manutenção foi acordada com stakeholders?
- [ ] A conformidade com LGPD/GDPR foi verificada?
- [ ] O volume de dados foi estimado corretamente?

---

> ⚠️ **Alerta:** Migrações são operações de alto risco. Nunca deixe de definir um plano de rollback antes do refinamento.
