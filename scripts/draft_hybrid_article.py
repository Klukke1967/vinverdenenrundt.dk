#!/usr/bin/env python3
"""
scripts/draft_hybrid_article.py
Hybrid vinartikel-generator for VinVerdenenRundt:
1. Trin 1 (Lokalt via Ollama / Qwen 2.5:14b på Mac Mini - 0 tokens):
   Genererer råfaglig research, geologi, terroir, kemi og afsnitsstruktur.
2. Trin 2 (Sky-model / Gemini Flash):
   Polerer sproget, fjerner oversættelsesfejl, sikrer Klaus Kryger-tonen og overholder 'Den Sorte Liste'.
3. Trin 3:
   Gemmer som Markdown og bygger sitet lokalt til godkendelse (auto_push=False).
"""

import os
import sys
import json
import urllib.request
from datetime import datetime

OLLAMA_URL = "http://192.168.68.62:11434/api/generate"
LOCAL_MODEL = "qwen2.5:14b"

BASE_DIR = "/Users/agenten/vinverdenenrundt"
sys.path.append(os.path.join(BASE_DIR, "scripts"))
try:
    from add_article import add_article, slugify
except ImportError:
    pass

def call_local_ollama(system_prompt: str, prompt: str, timeout: int = 120) -> str:
    """Kører den tunge faglige grov-generering på Mac Mini'ens lokale model (0 tokens)."""
    payload = {
        "model": LOCAL_MODEL,
        "prompt": f"System: {system_prompt}\n\nBruger: {prompt}\n\nAssistent:",
        "stream": False,
        "options": {
            "temperature": 0.3
        }
    }
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return res.get("response", "").strip()

def build_article_prompt(title: str, topic_summary: str, sections: list) -> tuple[str, str]:
    system_prompt = (
        "Du er en nørdet vin-analytiker og research-assistent for Klaus Kryger (VinVerdenenRundt.dk).\n"
        "Din opgave er at generere et dybdegående, fagligt råudkast til en vinartikel.\n"
        "Fokusér på hårde fakta: Terroir, geologi (jordbundstyper som kalk, mergel, skifer), "
        "kemi bag oxidation/dekantering/temperatur, druer og konkrete serveringstips.\n"
        "Ingen floskler som 'gudedråber' eller 'symfoni for ganen'."
    )
    
    sections_fmt = "\n".join([f"- {s}" for s in sections])
    user_prompt = (
        f"Skriv et komplet, detaljeret råudkast til artiklen med titlen: '{title}'\n\n"
        f"Baggrund og emne:\n{topic_summary}\n\n"
        f"Artiklen SKAL have følgende H2-sektioner:\n{sections_fmt}\n\n"
        "Gå i dybden med faglige detaljer i hver sektion."
    )
    return system_prompt, user_prompt

if __name__ == "__main__":
    print("Hybrid Article Drafter er klar.")
