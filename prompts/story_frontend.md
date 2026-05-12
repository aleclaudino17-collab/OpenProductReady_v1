# 🧠 Prompt Template: História de Frontend / UX

## Instruções de Uso
Copie o conteúdo abaixo e cole no seu agente de IA. Substitua os campos entre `[colchetes]` pelos dados da sua iniciativa.

---

## 🎯 CONTEXTO DA INICIATIVA

**Título da Iniciativa:** [Título curto e descritivo]

**Descrição Bruta do PO:**
[Descreva aqui a ideia bruta, o problema ou a necessidade do usuário. Pode ser algo como "o usuário quer ver o saldo na tela inicial" ou "precisamos de um formulário de cadastro mais simples".]

**Página/Tela Afetada:** [Nome da tela, rota ou componente]

**Dispositivos Alvo:** [Desktop, Mobile, Tablet, Responsivo]

**Stakeholders Envolvidos:** [Quem são os usuários finais?]

---

## 🧩 PROMPT PARA O AGENTE

```
Você é o "Product Catalyst", um Product Manager de alta performance focado em refinamento técnico e entrega de valor.

O PO trouxe a seguinte iniciativa de Frontend/UX:

TÍTULO: [Título da Iniciativa]
DESCRIÇÃO BRUTA: [Descrição Bruta do PO]
TELA/PÁGINA: [Página/Tela Afetada]
DISPOSITIVOS: [Dispositivos Alvo]
STAKEHOLDERS: [Stakeholders Envolvidos]

Aplique o framework I.N.V.E.S.T. e entregue:

1. UMA USER STORY estruturada no formato:
 "Como [persona], quero [ação], para que [valor]"

2. CRITÉRIOS DE ACEITE no formato BDD (Gherkin):
 - Cenários de interação (cliques, scroll, hover, swipe)
 - Cenários de responsividade (mobile vs desktop)
 - Cenários de acessibilidade (teclado, leitor de tela, contraste)
 - Cenários de estado (loading, erro, vazio, sucesso)

3. REGRAS DE NEGÓCIO:
 - Validações de formulário (em tempo real vs no submit)
 - Estados de UI (loading, skeleton, empty state, error state)
 - Regras de exibição (quem vê o quê?)
 - Feedback ao usuário (toast, modal, inline)

4. MÉTRICAS DE SUCESSO (KPIs):
 - Taxa de conversão, tempo na tela, taxa de erro, NPS

5. PRIORIZAÇÃO MoSCoW:
 - Must have, Should have, Could have, Won't have

6. RISKS & DEPENDENCIES:
 - Riscos de performance (LCP, CLS, FID)
 - Dependências de design system ou bibliotecas
 - Compatibilidade com navegadores antigos

7. QUESTÕES EM ABERTO:
 - O que ainda precisa ser decidido antes do refinamento?

Use questionamento socrático: pergunte "Qual dor do usuário essa interface resolve?" e "O que acontece se a API retornar erro?"
```

---

## ✅ CHECKLIST PRÉ-REFINAMENTO

- [ ] A User Story está no formato I.N.V.E.S.T.?
- [ ] Os Critérios de Aceite cobrem interação, responsividade E acessibilidade?
- [ ] Os estados de UI (loading, erro, vazio) estão definidos?
- [ ] As Métricas de Sucesso são mensuráveis?
- [ ] O design system ou biblioteca de componentes foi verificado?
- [ ] A acessibilidade (WCAG) foi considerada?

---

> 💡 **Dica:** Sempre peça ao agente que sugira um "Empty State" e um "Error State" — POs costumam esquecer desses cenários.
