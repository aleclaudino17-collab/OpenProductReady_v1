#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OpenProductReady - Jira Integration Script (Legacy)

Mantido para compatibilidade. Recomendado usar product_catalyst_auto.py
"""

import os
import sys
import argparse
import json
import re
from pathlib import Path
import requests
from dotenv import load_dotenv

load_dotenv()

JIRA_URL = os.getenv("JIRA_URL", "").rstrip("/")
JIRA_EMAIL = os.getenv("JIRA_EMAIL", "")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN", "")

def parse_story_file(filepath: str) -> dict:
    content = Path(filepath).read_text(encoding="utf-8")
    story_data = {
        "title": "",
        "description": "",
        "acceptance_criteria": "",
        "business_rules": "",
        "metrics": "",
        "priority": "Medium",
        "risks": "",
    }
    title_match = re.search(r'^#+\s*(.+)$', content, re.MULTILINE)
    if title_match:
        story_data["title"] = title_match.group(1).strip()
    sections = re.split(r'\n(?=##?\s)', content)
    for section in sections:
        section_lower = section.lower()
        if "critério" in section_lower or "aceite" in section_lower or "acceptance" in section_lower:
            story_data["acceptance_criteria"] = section.strip()
        elif "regra" in section_lower or "business rule" in section_lower:
            story_data["business_rules"] = section.strip()
        elif "métrica" in section_lower or "kpi" in section_lower or "metric" in section_lower:
            story_data["metrics"] = section.strip()
        elif "risco" in section_lower or "risk" in section_lower or "dependency" in section_lower:
            story_data["risks"] = section.strip()
        elif "descrição" in section_lower or "description" in section_lower:
            story_data["description"] = section.strip()
    if not story_data["description"]:
        story_data["description"] = content[:2000]
    if "must have" in content.lower():
        story_data["priority"] = "Highest"
    elif "should have" in content.lower():
        story_data["priority"] = "High"
    elif "could have" in content.lower():
        story_data["priority"] = "Medium"
    elif "won\'t have" in content.lower():
        story_data["priority"] = "Low"
    return story_data

def create_jira_issue(project_key: str, story_data: dict, issue_type: str = "Story") -> dict:
    if not all([JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN]):
        raise ValueError(
            "Configuração do Jira incompleta. "
            "Verifique as variáveis JIRA_URL, JIRA_EMAIL e JIRA_API_TOKEN no arquivo .env"
        )
    url = f"{JIRA_URL}/rest/api/2/issue"
    auth = (JIRA_EMAIL, JIRA_API_TOKEN)
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    description_parts = [
        story_data.get("description", ""),
        "\n\n---\n\n**Critérios de Aceite:**\n",
        story_data.get("acceptance_criteria", "Não especificado"),
        "\n\n---\n\n**Regras de Negócio:**\n",
        story_data.get("business_rules", "Não especificado"),
        "\n\n---\n\n**Métricas de Sucesso:**\n",
        story_data.get("metrics", "Não especificado"),
        "\n\n---\n\n**Riscos & Dependências:**\n",
        story_data.get("risks", "Não especificado"),
    ]
    full_description = "\n".join(description_parts)
    payload = {
        "fields": {
            "project": {"key": project_key},
            "summary": story_data["title"] or "Nova User Story",
            "description": full_description[:32767],
            "issuetype": {"name": issue_type},
            "priority": {"name": story_data.get("priority", "Medium")},
        }
    }
    response = requests.post(url, auth=auth, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    return response.json()

def main():
    parser = argparse.ArgumentParser(description="Cria uma Issue no Jira a partir do output do Product Catalyst")
    parser.add_argument("--file", "-f", required=True, help="Caminho para o arquivo .md com o output do agente")
    parser.add_argument("--project", "-p", required=True, help="Chave do projeto no Jira (ex: PROJ)")
    parser.add_argument("--type", "-t", default="Story", help="Tipo da Issue (Story, Bug, Task, Spike)")
    parser.add_argument("--dry-run", action="store_true", help="Simula a criação sem enviar para o Jira")
    args = parser.parse_args()

    print(f"📄 Parsing do arquivo: {args.file}")
    story_data = parse_story_file(args.file)
    print(f"📝 Título detectado: {story_data['title']}")
    print(f"🎯 Prioridade detectada: {story_data['priority']}")

    if args.dry_run:
        print("\n🔍 DRY RUN - Dados que seriam enviados:")
        print(json.dumps(story_data, indent=2, ensure_ascii=False))
        print("\n✅ Dry run concluído.")
        return

    print(f"\n🚀 Criando Issue no Jira (Projeto: {args.project}, Tipo: {args.type})...")
    try:
        result = create_jira_issue(args.project, story_data, args.type)
        issue_key = result.get("key")
        issue_url = f"{JIRA_URL}/browse/{issue_key}"
        print(f"\n✅ Issue criada com sucesso!")
        print(f" 🔑 Key: {issue_key}")
        print(f" 🔗 URL: {issue_url}")
    except requests.exceptions.HTTPError as e:
        print(f"\n❌ Erro ao criar Issue: {e}")
        if e.response is not None:
            print(f" Resposta: {e.response.text}")
        sys.exit(1)
    except ValueError as e:
        print(f"\n❌ Erro de configuração: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
