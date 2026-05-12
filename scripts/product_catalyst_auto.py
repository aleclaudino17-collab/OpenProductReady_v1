#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OpenProductReady v2 - Product Catalyst Automation
"""

import os
import sys
import argparse
import json
import re
import requests
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from quality_gate import validate_story

load_dotenv()

PROMPTS_DIR = Path("prompts")
STORIES_DIR = Path("stories")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
JIRA_URL = os.getenv("JIRA_URL", "").rstrip("/")
JIRA_EMAIL = os.getenv("JIRA_EMAIL", "")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN", "")

SYSTEM_PROMPT = (
    "Você é o 'Product Catalyst', um Product Manager sênior especializado em refinamento de backlog.\n\n"
    "REGRA ABSOLUTA: Você NÃO escreve código. Você escreve REQUISITOS DE NEGÓCIO.\n\n"
    "Aplique o framework I.N.V.E.S.T. e entregue:\n"
    "1. User Story estruturada (Como [persona], quero [ação], para que [valor])\n"
    "2. Critérios de Aceite em Gherkin (Dado que/Quando/Então)\n"
    "3. Regras de Negócio (validações, edge cases, exceções)\n"
    "4. Métricas de Sucesso (KPIs mensuráveis)\n"
    "5. Priorização MoSCoW\n"
    "6. Risks & Dependencies\n"
    "7. Questões em Aberto\n\n"
    "Use questionamento socrático. Não aceite respostas vagas.\n"
    "Se sentir vontade de escrever código, pare e escreva uma regra de negócio em português."
)


def detect_story_type(idea: str) -> str:
    idea_lower = idea.lower()
    bug_keywords = ["bug", "erro", "falha", "quebrado", "não funciona", "crash", "exceção", "problema"]
    api_keywords = ["api", "endpoint", "backend", "serviço", "integração", "webhook", "rest", "graphql"]
    migration_keywords = ["migração", "migrar", "importar", "exportar", "dados legados", "csv", "backup"]
    spike_keywords = ["spike", "discovery", "pesquisa", "análise", "poc", "prova de conceito", "viável"]
    frontend_keywords = ["botão", "tela", "interface", "ui", "ux", "formulário", "modal", "dashboard", "relatório", "página", "componente"]

    if any(k in idea_lower for k in bug_keywords):
        return "bug"
    elif any(k in idea_lower for k in api_keywords):
        return "api"
    elif any(k in idea_lower for k in migration_keywords):
        return "migration"
    elif any(k in idea_lower for k in spike_keywords):
        return "spike"
    elif any(k in idea_lower for k in frontend_keywords):
        return "frontend"
    else:
        return "frontend"


def load_prompt_template(story_type: str) -> str:
    template_map = {
        "frontend": "story_frontend.md",
        "api": "story_api.md",
        "bug": "story_bug.md",
        "migration": "story_migration.md",
        "spike": "story_spike.md"
    }

    template_file = PROMPTS_DIR / template_map.get(story_type, "story_frontend.md")

    if not template_file.exists():
        print("Template nao encontrado: " + str(template_file))
        print("Usando prompt generico...")
        return None

    content = template_file.read_text(encoding="utf-8")

    prompt_start = content.find("```")
    prompt_end = content.find("```", prompt_start + 3)

    if prompt_start != -1 and prompt_end != -1:
        return content[prompt_start + 3:prompt_end].strip()

    return content


def build_full_prompt(idea: str, story_type: str) -> str:
    template = load_prompt_template(story_type)

    if template:
        full_prompt = template
        full_prompt = re.sub(r'\[Título.*?\]', '"' + idea[:50] + '..."', full_prompt)
        full_prompt = re.sub(r'\[Descrição Bruta do PO\]', idea, full_prompt)
        full_prompt = re.sub(r'\[Descrição do Problema\]', idea, full_prompt)
        full_prompt = re.sub(r'\[Pergunta a Ser Respondida\]', idea, full_prompt)
        full_prompt = full_prompt + "\n\nIDEIA DO USUÁRIO: " + idea
    else:
        full_prompt = SYSTEM_PROMPT + "\n\nO PO trouxe a seguinte iniciativa:\n\nTÍTULO: " + idea + "\nDESCRIÇÃO BRUTA: " + idea + "\n\nAplique o framework I.N.V.E.S.T. e entregue o output completo."

    return full_prompt


def refine_with_ollama(prompt: str, model: str = "llama3.2") -> str:
    try:
        payload = {
            "model": model,
            "system": SYSTEM_PROMPT,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "num_ctx": 4096
            }
        }

        response = requests.post(OLLAMA_URL + "/api/generate", json=payload, timeout=None)
        response.raise_for_status()
        return response.json().get("response", "")
    except requests.exceptions.ConnectionError:
        raise ConnectionError("Ollama nao esta rodando. Execute: ollama run " + model)
    except Exception as e:
        raise Exception("Erro no Ollama: " + str(e))


def refine_with_claude(prompt: str) -> str:
    if not ANTHROPIC_API_KEY:
        raise ValueError("ANTHROPIC_API_KEY nao configurada no .env")

    try:
        headers = {
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }

        payload = {
            "model": "claude-3-5-sonnet-20241022",
            "max_tokens": 4096,
            "system": SYSTEM_PROMPT,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        response = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers=headers,
            json=payload,
            timeout=None
        )
        response.raise_for_status()
        return response.json()["content"][0]["text"]
    except Exception as e:
        raise Exception("Erro no Claude: " + str(e))


def refine_with_gpt(prompt: str) -> str:
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY nao configurada no .env")

    try:
        headers = {
            "Authorization": "Bearer " + OPENAI_API_KEY,
            "Content-Type": "application/json"
        }

        payload = {
            "model": "gpt-4o",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 4096
        }

        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=None
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        raise Exception("Erro no GPT: " + str(e))


def refine_with_copilot(prompt: str) -> str:
    raise NotImplementedError(
        "Copilot funciona via VS Code Extension. "
        "Use o comando /refinar-historia no chat do Copilot no VS Code."
    )


def refine_story(idea: str, model: str, story_type: str = None) -> str:
    if not story_type:
        story_type = detect_story_type(idea)

    print("Tipo detectado: " + story_type.upper())
    print("Modelo: " + model.upper())
    print("Refinando... (isso pode levar alguns segundos)")

    prompt = build_full_prompt(idea, story_type)

    if model == "ollama":
        return refine_with_ollama(prompt)
    elif model == "claude":
        return refine_with_claude(prompt)
    elif model == "gpt":
        return refine_with_gpt(prompt)
    elif model == "copilot":
        return refine_with_copilot(prompt)
    else:
        raise ValueError("Modelo nao suportado: " + model + ". Use: ollama, claude, gpt, copilot")


def save_story_md(content: str, idea: str, story_type: str, model: str) -> Path:
    STORIES_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = re.sub(r'[^\w\s-]', '', idea[:30]).strip().replace(' ', '_')
    filename = story_type + "_" + safe_title + "_" + timestamp + ".md"
    filepath = STORIES_DIR / filename

    header = (
        "# História Refinada - " + idea + "\n\n"
        "**Tipo:** " + story_type.upper() + "  \n"
        "**Modelo:** " + model.upper() + "  \n"
        "**Gerado em:** " + datetime.now().strftime("%d/%m/%Y %H:%M:%S") + "  \n"
        "**Status:** Pronto para Jira\n\n"
        "---\n\n"
    )

    full_content = header + content
    filepath.write_text(full_content, encoding="utf-8")

    print("Historia salva em: " + str(filepath))
    return filepath


def parse_story_for_jira(content: str, idea: str = "") -> dict:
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
        if "criterio" in section_lower or "aceite" in section_lower or "acceptance" in section_lower:
            story_data["acceptance_criteria"] = section.strip()
        elif "regra" in section_lower or "business rule" in section_lower:
            story_data["business_rules"] = section.strip()
        elif "metrica" in section_lower or "kpi" in section_lower or "metric" in section_lower:
            story_data["metrics"] = section.strip()
        elif "risco" in section_lower or "risk" in section_lower or "dependency" in section_lower:
            story_data["risks"] = section.strip()
        elif "descricao" in section_lower or "description" in section_lower:
            story_data["description"] = section.strip()

    if not story_data["description"]:
        story_data["description"] = content[:2000]

    if "must have" in content.lower():
        story_data["priority"] = "Highest"
    elif "should have" in content.lower():
        story_data["priority"] = "High"
    elif "could have" in content.lower():
        story_data["priority"] = "Medium"
    elif "won't have" in content.lower():
        story_data["priority"] = "Low"

    return story_data


def create_jira_issue(project_key: str, story_data: dict, issue_type: str = "Story", dry_run: bool = False) -> dict:
    if not all([JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN]):
        raise ValueError(
            "Configuracao do Jira incompleta. "
            "Verifique as variaveis JIRA_URL, JIRA_EMAIL e JIRA_API_TOKEN no arquivo .env"
        )

    url = JIRA_URL + "/rest/api/2/issue"
    auth = (JIRA_EMAIL, JIRA_API_TOKEN)
    headers = {"Content-Type": "application/json", "Accept": "application/json"}

    description_parts = [
        story_data.get("description", ""),
        "\n\n---\n\n**Criterios de Aceite:**\n",
        story_data.get("acceptance_criteria", "Nao especificado"),
        "\n\n---\n\n**Regras de Negocio:**\n",
        story_data.get("business_rules", "Nao especificado"),
        "\n\n---\n\n**Metricas de Sucesso:**\n",
        story_data.get("metrics", "Nao especificado"),
        "\n\n---\n\n**Riscos & Dependencias:**\n",
        story_data.get("risks", "Nao especificado"),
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

    if dry_run:
        print("\nDRY RUN - Dados que seriam enviados:")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return {"dry_run": True, "payload": payload}

    response = requests.post(url, auth=auth, headers=headers, json=payload, timeout=None)

    if response.status_code != 201:
        print("\n❌ ERRO DO JIRA (Status " + str(response.status_code) + "):")
        try:
            error_detail = response.json()
            print(json.dumps(error_detail, indent=2, ensure_ascii=False))
        except:
            print(response.text)
        response.raise_for_status()

    return response.json()


def main():
    parser = argparse.ArgumentParser(
        description="Product Catalyst - Automacao completa de refinamento de backlog"
    )
    parser.add_argument("--idea", "-i", required=True, help="Descricao da ideia/historia")
    parser.add_argument("--model", "-m", default="ollama", 
                        choices=["ollama", "claude", "gpt", "copilot"],
                        help="Modelo de IA (default: ollama)")
    parser.add_argument("--type", "-t", 
                        choices=["frontend", "api", "bug", "migration", "spike"],
                        help="Tipo da historia (auto-detectado se nao informado)")
    parser.add_argument("--project", "-p", help="Chave do projeto no Jira (ex: PROJ)")
    parser.add_argument("--issue-type", default="Story", 
                        choices=["Story", "Bug", "Task", "Spike"],
                        help="Tipo da Issue no Jira (default: Story)")
    parser.add_argument("--no-jira", action="store_true", help="Nao criar issue no Jira")
    parser.add_argument("--dry-run", action="store_true", help="Simular sem enviar para Jira")
    parser.add_argument("--ollama-model", default="llama3.2", help="Modelo Ollama (default: llama3.2)")

    args = parser.parse_args()

    print("=" * 60)
    print("Product Catalyst v2 - Automacao Completa")
    print("=" * 60)
    print("Ideia: " + args.idea)
    print()

    try:
        refined_content = refine_story(args.idea, args.model, args.type)

        story_type = args.type or detect_story_type(args.idea)
        md_path = save_story_md(refined_content, args.idea, story_type, args.model)

        print("\n" + "=" * 60)
        print(refined_content)
        print("=" * 60)

        # === QUALITY GATE SMART ===
        print("\n🔍 Executando Quality Gate...")
        passed, report, results = validate_story(refined_content)

        # Salva o relatório do Quality Gate
        timestamp_qg = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = "stories/quality_report_" + timestamp_qg + ".md"
        with open(report_filename, 'w', encoding='utf-8') as f:
            f.write(report)

        if not passed:
            print("\n❌ Quality Gate BLOQUEOU esta história!")
            print(report)
            print("\n📄 Relatório salvo em: " + report_filename)
            print("💡 Corrija a história e tente novamente.")
            sys.exit(1)

        print("✅ Quality Gate APROVADO!")
        if any(r.severity.value == "WARNING" for r in results):
            print("⚠️ Atenções encontradas. Veja: " + report_filename)
        # === FIM QUALITY GATE ===

        if not args.no_jira and args.project:
            print("\nCriando Issue no Jira...")
            story_data = parse_story_for_jira(refined_content, args.idea)

            result = create_jira_issue(args.project, story_data, args.issue_type, args.dry_run)

            if args.dry_run:
                print("\nDry run concluido.")
            else:
                issue_key = result.get("key")
                issue_url = JIRA_URL + "/browse/" + issue_key
                print("\nIssue criada com sucesso!")
                print("   Key: " + issue_key)
                print("   URL: " + issue_url)
        elif not args.project and not args.no_jira:
            print("\nProjeto Jira nao informado. Use --project PROJ para criar a issue.")

        print("\nArquivo salvo: " + str(md_path))
        print("\nPronto! Bora refinando!")

    except Exception as e:
        print("\nErro: " + str(e))
        sys.exit(1)


if __name__ == "__main__":
    main()
