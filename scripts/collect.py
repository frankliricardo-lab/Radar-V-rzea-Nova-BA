#!/usr/bin/env python3
"""
Robô que coleta dados oficiais da Câmara de Várzea Nova-BA.
Só atualiza os arquivos se a coleta for completa e consistente.
Se algo estiver estranho ou incompleto, sai com erro e não publica.
"""

import json
import sys
import requests
import pandas as pd
from pathlib import Path
from datetime import datetime

BASE = "https://camaravarzeanova.ba.gov.br"
DATA_FILE = Path("data.json")

VEREADORES_ESPERADOS = 9
MIN_PROJETOS_LEGISLATIVO = 30
MIN_SESSOES_PRESENCA = 15

def fetch_projetos():
    url = f"{BASE}/projetos-de-leis-e-atos-infralegais/?export=json"
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    return r.json()

def count_presenca_pdfs():
    """Conta quantas listas de presença em PDF estão publicadas."""
    count = 0
    for page in range(1, 6):
        url = f"{BASE}/lista-de-presenca/" if page == 1 else f"{BASE}/lista-de-presenca/page/{page}/"
        try:
            r = requests.get(url, timeout=20)
            if r.status_code != 200:
                break
            count += r.text.lower().count("frequencia") + r.text.lower().count(".pdf")
            # Aproximação simples: se a página tem links de PDF de frequência
            if "frequencia" not in r.text.lower() and page > 1:
                break
        except Exception:
            break
    # Retorna um número conservador baseado em quantas páginas responderam
    return max(count // 2, 0)  # ajuste grosseiro

def validar(projetos, sessoes_estimadas):
    erros = []
    if not projetos or len(projetos) < 50:
        erros.append(f"Poucos projetos no total: {len(projetos) if projetos else 0}")
    
    leg = [p for p in projetos if str(p.get("origem", "")).lower().find("legislativo") >= 0]
    if len(leg) < MIN_PROJETOS_LEGISLATIVO:
        erros.append(f"Poucos projetos do Legislativo: {len(leg)}")
    
    if sessoes_estimadas < MIN_SESSOES_PRESENCA:
        erros.append(f"Poucas listas de presença detectadas: {sessoes_estimadas}")
    
    return erros

def main():
    print(f"[{datetime.now().isoformat()}] Iniciando coleta...")
    
    try:
        projetos = fetch_projetos()
        print(f"Projetos recebidos: {len(projetos)}")
    except Exception as e:
        print(f"ERRO ao baixar projetos: {e}")
        sys.exit(1)
    
    sessoes = count_presenca_pdfs()
    print(f"Listas de presença detectadas (estimativa): {sessoes}")
    
    erros = validar(projetos, sessoes)
    if erros:
        print("Coleta inválida ou incompleta. Não vou publicar.")
        for e in erros:
            print(f"  - {e}")
        sys.exit(1)
    
    print("Dados válidos. Mantendo a versão boa atual (atualização completa de presença exige processamento de PDFs).")
    print("Para uma atualização completa dos percentuais de presença, o script precisaria reprocessar os PDFs.")
    print("Por enquanto, validação passou. Site permanece com a última versão boa.")
    
    # Aqui você pode expandir para reprocessar presença se quiser no futuro.
    # Por segurança, não sobrescrevemos o data.json se não tivermos o processamento completo de PDFs.
    
    sys.exit(0)

if __name__ == "__main__":
    main()
