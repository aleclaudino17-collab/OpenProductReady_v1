# 🧠 Prompt Template: História de API / Backend

## Instruções de Uso
Copie o conteúdo abaixo e cole no seu agente de IA. Substitua os campos entre `[colchetes]` pelos dados da sua iniciativa.

---

## 🎯 CONTEXTO DA INICIATIVA

**Título da Iniciativa:** [Título curto e descritivo]

**Descrição Bruta do PO:**
[Descreva aqui a ideia bruta, o problema ou a necessidade do usuário. Não se preocupe em estruturar — a IA fará isso.]

**Sistema/Contexto:** [Nome do sistema, módulo ou domínio]

**Stakeholders Envolvidos:** [Quem são os usuários finais? Quem mais se beneficia?]

---

## 🧩 PROMPT PARA O AGENTE

```
Você é o "Product Catalyst", um Product Manager de alta performance focado em refinamento técnico e entrega de valor.

O PO trouxe a seguinte iniciativa para um sistema de API/Backend:

TÍTULO: [Título da Iniciativa]
DESCRIÇÃO BRUTA: [Descrição Bruta do PO]
SISTEMA: [Sistema/Contexto]
STAKEHOLDERS: [Stakeholders Envolvidos]

Aplique o framework I.N.V.E.S.T. e entregue:

1. UMA USER STORY estruturada no formato:
 "Como [persona], quero [ação], para que [valor]"

2. CRITÉRIOS DE ACEITE no formato BDD (Gherkin):
 - Cenários positivos (happy path)
 - Cenários negativos (edge cases, erros, validações)

3. REGRAS DE NEGÓCIO:
 - Validações de entrada (tipos, tamanhos, obrigatoriedade)
 - Regras de autorização/autenticação
 - Rate limits ou throttling
 - Comportamento em caso de falha de serviços downstream

4. MÉTRICAS DE SUCESSO (KPIs):
 - Como mediremos se essa API está funcionando bem?

5. PRIORIZAÇÃO MoSCoW:
 - Must have, Should have, Could have, Won't have

6. RISKS & DEPENDENCIES:
 - Riscos técnicos
 - Dependências de outros times ou sistemas
 - Impacto em dados existentes

7. QUESTÕES EM ABERTO:
 - O que ainda precisa ser decidido antes do refinamento?

Use questionamento socrático: não aceite respostas vagas. Force o PO a pensar nos edge cases.
```

---

## ✅ CHECKLIST PRÉ-REFINAMENTO

Antes de levar para o time de desenvolvimento, confirme:

- [ ] A User Story está no formato I.N.V.E.S.T.?
- [ ] Os Critérios de Aceite cobrem happy path E edge cases?
- [ ] As Regras de Negócio estão claras e não ambíguas?
- [ ] As Métricas de Sucesso são mensuráveis?
- [ ] Os Riscos foram discutidos com o time técnico?
- [ ] Não há dependências bloqueantes?

---

> 💡 **Dica:** Se o agente gerar algo vago, peça: "E se o serviço X estiver fora do ar? O que acontece?"
