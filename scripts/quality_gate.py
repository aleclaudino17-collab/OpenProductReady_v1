#!/usr/bin/env python3
# scripts/quality_gate.py
"""
Quality Gate SMART para OpenProductReady
Valida se uma história gerada pela IA está realmente "Ready"
"""

import re
import json
from dataclasses import dataclass
from typing import List, Tuple
from enum import Enum

class Severity(Enum):
    BLOCKER = "BLOCKER"    # Impede salvamento/cadastro no Jira
    WARNING = "WARNING"    # Alerta, mas permite prosseguir
    PASS = "PASS"

@dataclass
class CheckResult:
    rule: str
    severity: Severity
    message: str
    details: str = ""

class QualityGate:
    def __init__(self):
        self.results: List[CheckResult] = []

    def validate(self, story_content: str) -> Tuple[bool, List[CheckResult]]:
        """
        Executa todas as validações e retorna:
        - passed (bool): True se não houver BLOCKERS
        - results (list): todos os checks executados
        """
        self.results = []

        # 1. Estrutura da User Story
        self._check_user_story_format(story_content)

        # 2. Critérios de Aceite SMART / Gherkin
        self._check_acceptance_criteria(story_content)

        # 3. Cenário de erro
        self._check_error_scenario(story_content)

        # 4. Regras de Negócio
        self._check_business_rules(story_content)

        # 5. Dependências
        self._check_dependencies(story_content)

        # 6. Estimativa
        self._check_estimation(story_content)

        has_blockers = any(r.severity == Severity.BLOCKER for r in self.results)
        return not has_blockers, self.results

    def _check_user_story_format(self, content: str):
        """Verifica formato clássico: Como... quero... para que..."""
        pattern = r"Como\s+.+?\s+quero\s+.+?\s+para\s+que\s+.+"
        if re.search(pattern, content, re.IGNORECASE | re.DOTALL):
            self.results.append(CheckResult(
                rule="User Story Format",
                severity=Severity.PASS,
                message="✅ Formato correto: Como... quero... para que..."
            ))
        else:
            self.results.append(CheckResult(
                rule="User Story Format",
                severity=Severity.BLOCKER,
                message="❌ User Story não segue o formato padrão",
                details="Deve conter: 'Como [persona], quero [ação], para que [benefício]'"
            ))

    def _check_acceptance_criteria(self, content: str):
        """Verifica se há critérios de aceite em formato BDD/Gherkin"""
        gherkin_pattern = r"(Dado|Given|Quando|When|Então|Then).+"
        matches = re.findall(gherkin_pattern, content, re.IGNORECASE)

        if len(matches) >= 2:  # Pelo menos 1 cenário completo (Dado + Então)
            self.results.append(CheckResult(
                rule="Acceptance Criteria (Gherkin)",
                severity=Severity.PASS,
                message=f"✅ {len(matches)} elementos Gherkin encontrados"
            ))
        else:
            self.results.append(CheckResult(
                rule="Acceptance Criteria (Gherkin)",
                severity=Severity.BLOCKER,
                message="❌ Critérios de aceite insuficientes ou fora do padrão BDD",
                details="Use formato: Dado... Quando... Então..."
            ))

    def _check_error_scenario(self, content: str):
        """Verifica se existe pelo menos 1 cenário de erro/negativo"""
        error_keywords = [
            "erro", "falha", "inválido", "inválida", "não encontrado",
            "sem permissão", "não autorizado", "exception", "timeout",
            "não existe", "vazio", "nulo", "null"
        ]

        # Procura na seção de critérios de aceite
        ac_section = self._extract_section(content, ["Critérios de Aceite", "Acceptance Criteria"])

        if ac_section and any(kw in ac_section.lower() for kw in error_keywords):
            self.results.append(CheckResult(
                rule="Error Scenario",
                severity=Severity.PASS,
                message="✅ Cenário de erro/negativo presente"
            ))
        else:
            self.results.append(CheckResult(
                rule="Error Scenario",
                severity=Severity.BLOCKER,
                message="❌ Falta cenário de erro",
                details="Adicione pelo menos um critério que teste fluxo de exceção (ex: dados inválidos, sem permissão)"
            ))

    def _check_business_rules(self, content: str):
        """Verifica seção de Regras de Negócio"""
        br_section = self._extract_section(content, ["Regras de Negócio", "Business Rules", "Regras"])

        if br_section and len(br_section.strip()) > 20:
            self.results.append(CheckResult(
                rule="Business Rules",
                severity=Severity.PASS,
                message="✅ Regras de negócio documentadas"
            ))
        else:
            self.results.append(CheckResult(
                rule="Business Rules",
                severity=Severity.WARNING,
                message="⚠️ Regras de negócio ausentes ou muito curtas",
                details="Documente exceções, validações e comportamentos específicos do domínio"
            ))

    def _check_dependencies(self, content: str):
        """Verifica seção de Dependências"""
        dep_section = self._extract_section(content, ["Dependências", "Dependencies", "Riscos e Dependências"])

        if dep_section:
            self.results.append(CheckResult(
                rule="Dependencies",
                severity=Severity.PASS,
                message="✅ Dependências mapeadas"
            ))
        else:
            self.results.append(CheckResult(
                rule="Dependencies",
                severity=Severity.BLOCKER,
                message="❌ Seção de Dependências ausente",
                details="Adicione 'Dependências: Nenhuma' se não houver dependências"
            ))

    def _check_estimation(self, content: str):
        """Verifica se há sugestão de tamanho/esforço"""
        estimation_patterns = [
            r"(story point|ponto de história|sp)[\s:]*\d+",
            r"(t-shirt size|tamanho)[\s:]*(P|M|G|XS|S|L|XL)",
            r"(estimativa|estimate)[\s:]*\d+",
            r"(horas|dias|semanas)[\s:]*\d+"
        ]

        found = any(re.search(p, content, re.IGNORECASE) for p in estimation_patterns)

        if found:
            self.results.append(CheckResult(
                rule="Estimation",
                severity=Severity.PASS,
                message="✅ Estimativa presente"
            ))
        else:
            self.results.append(CheckResult(
                rule="Estimation",
                severity=Severity.WARNING,
                message="⚠️ Sem estimativa de tamanho",
                details="Sugira Story Points, T-shirt size ou estimativa em horas"
            ))

    def _extract_section(self, content: str, headers: List[str]) -> str:
        """Extrai conteúdo de uma seção baseada nos headers possíveis"""
        lines = content.split('\n')
        capturing = False
        section_lines = []

        for line in lines:
            # Detecta início da seção
            if any(h.lower() in line.lower() for h in headers) and not capturing:
                capturing = True
                continue

            # Detecta fim da seção (nova seção ou linha em branco dupla)
            if capturing and line.startswith('#') and not any(h.lower() in line.lower() for h in headers):
                break

            if capturing:
                section_lines.append(line)

        return '\n'.join(section_lines).strip()

    def generate_report(self) -> str:
        """Gera relatório formatado em Markdown"""
        lines = ["# 🛡️ Quality Gate Report\n"]

        blockers = [r for r in self.results if r.severity == Severity.BLOCKER]
        warnings = [r for r in self.results if r.severity == Severity.WARNING]
        passed = [r for r in self.results if r.severity == Severity.PASS]

        # Resumo
        lines.append(f"**Resultado:** {'✅ PASSOU' if not blockers else '❌ BLOQUEADO'}\n")
        lines.append(f"- ✅ Passou: {len(passed)}")
        lines.append(f"- ⚠️ Atenções: {len(warnings)}")
        lines.append(f"- ❌ Bloqueadores: {len(blockers)}\n")

        # Detalhes
        if blockers:
            lines.append("## ❌ Bloqueadores (devem ser corrigidos)\n")
            for r in blockers:
                lines.append(f"### {r.rule}")
                lines.append(f"{r.message}")
                if r.details:
                    lines.append(f"> 💡 {r.details}")
                lines.append("")

        if warnings:
            lines.append("## ⚠️ Atenções (recomendados)\n")
            for r in warnings:
                lines.append(f"### {r.rule}")
                lines.append(f"{r.message}")
                if r.details:
                    lines.append(f"> 💡 {r.details}")
                lines.append("")

        if passed:
            lines.append("## ✅ Checklist Aprovado\n")
            for r in passed:
                lines.append(f"- {r.message}")
            lines.append("")

        return '\n'.join(lines)


# Função de conveniência para integração
def validate_story(story_content: str) -> Tuple[bool, str, List[CheckResult]]:
    """
    Interface simples para integrar no product_catalyst_auto.py

    Retorna:
    - passed (bool): pode salvar no Jira?
    - report (str): relatório em Markdown
    - results (list): objetos detalhados para log/programação
    """
    gate = QualityGate()
    passed, results = gate.validate(story_content)
    report = gate.generate_report()
    return passed, report, results


if __name__ == "__main__":
    # Teste com uma história de exemplo
    test_story = """
# História: Criação de botão relatório Cadastro de clientes

## User Story
Como analista de vendas, quero gerar um relatório de clientes cadastrados, 
para que eu possa acompanhar o crescimento da base.

## Critérios de Aceite
Dado que estou na tela de cadastro de clientes
Quando clico no botão "Gerar Relatório"
Então o sistema deve exibir o relatório em PDF

## Regras de Negócio
- O relatório deve conter apenas clientes ativos
- Máximo de 1000 registros por página

## Dependências
- API de clientes deve estar disponível

## Estimativa
Story Points: 5
"""

    passed, report, results = validate_story(test_story)
    print(report)
    print(f"\n{'='*50}")
    print(f"Pode salvar no Jira? {'SIM' if passed else 'NÃO'}")
