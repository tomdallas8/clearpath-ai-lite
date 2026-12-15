from __future__ import annotations

import json
import re
from typing import Any, Dict, List

from ollama_client import OllamaError, chat


ANALYST_SYSTEM_PROMPT = """Sei un analista di progetto conciso e pratico.
Analizza la richiesta dell'utente e rispondi ESCLUSIVAMENTE con un oggetto JSON valido con queste chiavi:
{
  "obiettivo": "stringa sintetica",
  "funzioni_richieste": ["stringa", "..."],
  "vincoli": ["stringa", "..."],
  "informazioni_mancanti": ["stringa", "..."]
}
Non inventare requisiti non richiesti. Non aggiungere testo fuori dal JSON."""

PLANNER_SYSTEM_PROMPT = """Sei un pianificatore operativo pratico.
A partire dalla richiesta e dall'analisi, crea un piano d'azione in 4 passaggi chiari.
Rispondi ESCLUSIVAMENTE con un oggetto JSON valido con questa chiave:
{
  "passaggi": [
    "1. ...",
    "2. ...",
    "3. ...",
    "4. ..."
  ]
}
Non aggiungere testo fuori dal JSON."""


def _extract_json(raw_text: str) -> Dict[str, Any]:
    """Estrae un oggetto JSON anche se il modello aggiunge blocchi markdown o testo extra."""
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        parsed = json.loads(cleaned)
        if isinstance(parsed, dict):
            return parsed
    except json.JSONDecodeError:
        pass

    match = re.search(r"\{.*\}", cleaned, flags=re.DOTALL)
    if match:
        parsed = json.loads(match.group(0))
        if isinstance(parsed, dict):
            return parsed

    raise ValueError("La risposta del modello non contiene un oggetto JSON valido.")


def _as_str_list(value: Any) -> List[str]:
    if not isinstance(value, list):
        return []
    return [str(item).strip() for item in value if str(item).strip()]


def run_analyst_lite(problem: str, model: str) -> Dict[str, Any]:
    """Esegue l'Agente 1 (Analisi) in modalità Lite."""
    user_prompt = f"Richiesta dell'utente:\n{problem.strip()}"
    res = chat(
        system_prompt=ANALYST_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        max_tokens=350,
        schema="json",
        temperature=0.2,
        label="ANALYST LITE",
    )
    data = _extract_json(res["content"])
    return {
        "obiettivo": str(data.get("obiettivo", "")).strip() or "Obiettivo non specificato",
        "funzioni_richieste": _as_str_list(data.get("funzioni_richieste")),
        "vincoli": _as_str_list(data.get("vincoli")),
        "informazioni_mancanti": _as_str_list(data.get("informazioni_mancanti")),
    }


def run_planner_lite(problem: str, analysis: Dict[str, Any], model: str) -> List[str]:
    """Esegue l'Agente 2 (Piano in 4 passaggi) in modalità Lite."""
    user_prompt = (
        f"Richiesta dell'utente:\n{problem.strip()}\n\n"
        f"Analisi sintetizzata:\n{json.dumps(analysis, ensure_ascii=False, indent=2)}"
    )
    res = chat(
        system_prompt=PLANNER_SYSTEM_PROMPT,
        user_prompt=user_prompt,
        max_tokens=350,
        schema="json",
        temperature=0.3,
        label="PLANNER LITE",
    )
    data = _extract_json(res["content"])
    steps = _as_str_list(data.get("passaggi"))
    if not steps:
        raise ValueError("Il piano generato non contiene passaggi validi.")
    return steps[:4]


def run_lite_pipeline(problem: str, model: str) -> Dict[str, Any]:
    """Esegue la pipeline base a 2 agenti: Analyst -> Planner."""
    analysis = run_analyst_lite(problem=problem, model=model)
    plan = run_planner_lite(problem=problem, analysis=analysis, model=model)
    return {
        "problema": problem.strip(),
        "modello": model,
        "analisi": analysis,
        "piano": plan,
    }


def format_lite_report(result: Dict[str, Any]) -> str:
    """Formatta l'output in testo leggibile per il terminale."""
    analysis = result["analisi"]
    plan = result["piano"]

    lines = [
        "\n=======================================================",
        "CLEARPATH AI LITE - RISULTATO",
        "=======================================================",
        f"Problema: {result['problema']}",
        "\n1. ANALISI",
        f"- Obiettivo: {analysis['obiettivo']}",
    ]

    if analysis["funzioni_richieste"]:
        lines.append("- Funzioni richieste: " + "; ".join(analysis["funzioni_richieste"]))
    if analysis["vincoli"]:
        lines.append("- Vincoli: " + "; ".join(analysis["vincoli"]))
    if analysis["informazioni_mancanti"]:
        lines.append("- Informazioni mancanti: " + "; ".join(analysis["informazioni_mancanti"]))

    lines.append("\n2. PIANO IN 4 PASSAGGI")
    for idx, step in enumerate(plan, start=1):
        clean_step = re.sub(r"^\d+[\).\-\s]+", "", step).strip()
        lines.append(f"{idx}. {clean_step}")

    lines.append("\n-------------------------------------------------------")
    lines.append("Nota: questa è la versione Lite (2 agenti).")
    lines.append("Per revisione critica dei rischi, auto-correzione e report .md/.json")
    lines.append("vedi CLEARPATH AI Pro nel README.")
    lines.append("=======================================================\n")
    return "\n".join(lines)


__all__ = [
    "OllamaError",
    "run_analyst_lite",
    "run_planner_lite",
    "run_lite_pipeline",
    "format_lite_report",
]