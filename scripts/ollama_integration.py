#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
OpenProductReady - Ollama Integration Script (Legacy)

Mantido para compatibilidade. Recomendado usar product_catalyst_auto.py
"""

import os
import sys
import argparse
import json
import requests
from pathlib import Path

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")

SYSTEM_PROMPT = """Voce e o \"Product Catalyst\", um Product Manager de alta performance focado em refinamento tecnico e entrega de valor.

Aplique o framework I.N.V.E.S.T. e entregue:
1. User Story estruturada no formato \"Como [persona], quero [acao], para que [valor]\"
2. Criterios de Aceite no formato BDD (Gherkin) - inclua happy path e edge cases
3. Regras de Negocio - identifique excecoes e comportamentos esquecidos
4. Metricas de Sucesso (KPIs) - como medir se deu certo
5. Priorizacao MoSCoW (Must/Should/Could/Won't Have)
6. Risks & Dependencies - o que pode dar errado tecnicamente

Use questionamento socratico. Nao aceite respostas vagas."""

def check_ollama_running():
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False

def list_models():
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get("models", [])
            return [m["name"] for m in models]
        return []
    except:
        return []

def refine_with_ollama(idea: str, model: str = "llama3.2") -> str:
    prompt = f"""O PO trouxe a seguinte ideia:

"""{idea}"""

Aplique o framework I.N.V.E.S.T. e entregue o output completo."""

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

    response = requests.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=120)
    response.raise_for_status()
    return response.json().get("response", "")

def interactive_mode(model: str):
    print("\n" + "="*60)
    print("🚀 Product Catalyst + Llama (Ollama)")
    print("="*60)
    print("Digite sua ideia ou 'sair' para encerrar.\n")

    conversation_history = []

    while True:
        user_input = input("💡 Sua ideia: ").strip()
        if user_input.lower() in ["sair", "exit", "quit"]:
            print("\n👋 Ate logo!")
            break
        if not user_input:
            continue

        print("\n🤔 Product Catalyst esta pensando...")
        full_prompt = user_input
        if conversation_history:
            context = "\n\nContexto da conversa:\n"
            for msg in conversation_history[-3:]:
                context += f"\n{msg}\n"
            full_prompt += context

        try:
            response = refine_with_ollama(full_prompt, model)
            print("\n" + "-"*60)
            print(response)
            print("-"*60 + "\n")
            conversation_history.append(f"PO: {user_input}")
            conversation_history.append(f"Product Catalyst: {response[:200]}...")
            save = input("💾 Salvar esta resposta? (s/n): ").strip().lower()
            if save == "s":
                save_response(response)
        except requests.exceptions.ConnectionError:
            print("\n❌ Erro: Ollama nao esta rodando!")
            break
        except Exception as e:
            print(f"\n❌ Erro: {e}")

def save_response(response: str, output_dir: str = "stories"):
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"story_llama_{timestamp}.md"
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    content = f"""# Historia Refinada - Llama

Gerado em: {datetime.now().strftime("%d/%m/%Y %H:%M")}
Modelo: Llama via Ollama

---

{response}

---
> Gerado pelo Product Catalyst via OpenProductReady + Ollama
"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"\n✅ Salvo em: {filepath}")

def main():
    parser = argparse.ArgumentParser(description="Refina historias usando Llama local via Ollama")
    parser.add_argument("--file", "-f", help="Caminho para arquivo .md com a ideia")
    parser.add_argument("--model", "-m", default="llama3.2", help="Modelo Ollama (default: llama3.2)")
    parser.add_argument("--interactive", "-i", action="store_true", help="Modo interativo")
    parser.add_argument("--list-models", "-l", action="store_true", help="Lista modelos disponiveis")
    args = parser.parse_args()

    if not check_ollama_running():
        print("\n❌ Ollama nao esta rodando!")
        print("\nPara iniciar:")
        print(" 1. Instale: https://ollama.com/download")
        print(" 2. Rode no terminal: ollama run " + args.model)
        sys.exit(1)

    if args.list_models:
        models = list_models()
        print("\n📦 Modelos disponiveis:")
        for m in models:
            print(f" - {m}")
        return

    if args.interactive:
        interactive_mode(args.model)
        return

    if args.file:
        if not os.path.exists(args.file):
            print(f"\n❌ Arquivo nao encontrado: {args.file}")
            sys.exit(1)
        content = Path(args.file).read_text(encoding="utf-8")
        print("\n🤔 Product Catalyst esta refinando...")
        try:
            response = refine_with_ollama(content, args.model)
            print("\n" + "="*60)
            print(response)
            print("="*60)
            save_response(response)
        except Exception as e:
            print(f"\n❌ Erro: {e}")
            sys.exit(1)
    else:
        print("\nUse --interactive para modo conversacional ou --file para arquivo.")
        print("Exemplo: python ollama_integration.py --interactive")

if __name__ == "__main__":
    main()
