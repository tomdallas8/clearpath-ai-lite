from __future__ import annotations

import sys

from agents_lite import OllamaError, format_lite_report, run_lite_pipeline
from ollama_client import MODEL, check_ollama


def main() -> int:
    print("=======================================================")
    print("               CLEARPATH AI LITE")
    print("         2-Agent Local Planner (Ollama)")
    print("=======================================================")

    server_ok, model_ok = check_ollama()
    if not server_ok:
        print("[ERRORE] Ollama non raggiungibile su http://localhost:11434. Avvia Ollama e riprova.")
        return 1

    if not model_ok:
        print(f"[ERRORE] Modello '{MODEL}' non trovato. Esegui: ollama pull {MODEL}")
        return 1

    print(f"[OK] Ollama attivo | Modello in uso: {MODEL}")
    print("Scrivi la tua idea o il tuo problema. Scrivi ESCI per uscire.\n")

    while True:
        try:
            user_input = input("CLEARPATH LITE > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nUscita.")
            break

        if not user_input:
            continue

        if user_input.upper() in {"ESCI", "EXIT", "QUIT"}:
            print("Chiusura programma.")
            break

        print("\n[1/2] Analisi in corso...")
        print("[2/2] Generazione piano in corso...")

        try:
            result = run_lite_pipeline(problem=user_input, model=MODEL)
        except (OllamaError, ValueError) as exc:
            print(f"[AVVISO] Errore durante l'elaborazione: {exc}\n")
            continue

        print(format_lite_report(result))

    return 0


if __name__ == "__main__":
    sys.exit(main())