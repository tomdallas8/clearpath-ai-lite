import json
import time
import urllib.request
import urllib.error


BASE_URL = "http://localhost:11434"
OLLAMA_URL = BASE_URL + "/api/chat"
TAGS_URL = BASE_URL + "/api/tags"
MODEL = "llama3.2"
TIMEOUT_SECONDS = 240


class OllamaError(Exception):
    pass


def check_ollama():
    """Restituisce (server_raggiungibile, modello_installato)."""
    try:
        with urllib.request.urlopen(TAGS_URL, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception:
        return False, False

    names = [m.get("name", "") for m in data.get("models", [])]
    model_ok = any(
        name == MODEL or name.startswith(MODEL + ":")
        for name in names
    )
    return True, model_ok


def chat(system_prompt, user_prompt, max_tokens=512,
         schema=None, temperature=0.2, label=""):
    """
    Chiama Ollama e restituisce un dizionario con:
    content, truncated, done_reason, eval_count, prompt_eval_count, seconds.
    """
    payload = {
        "model": MODEL,
        "stream": False,
        "keep_alive": "10m",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
            "num_ctx": 4096
        }
    }

    if schema is not None:
        payload["format"] = schema

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        OLLAMA_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    start = time.time()

    try:
        with urllib.request.urlopen(
            request, timeout=TIMEOUT_SECONDS
        ) as response:
            result = json.loads(response.read().decode("utf-8"))

    except urllib.error.URLError as error:
        raise OllamaError(
            f"Connessione a Ollama non riuscita: {error}"
        )

    except Exception as error:
        raise OllamaError(
            f"Errore durante la richiesta (timeout incluso): {error}"
        )

    seconds = time.time() - start

    message = result.get("message") or {}
    content = (message.get("content") or "").strip()

    reason = result.get("done_reason")
    generated = result.get("eval_count", 0)
    prompt_tokens = result.get("prompt_eval_count", 0)

    print(
        f"   [LLM] {label} | prompt: {prompt_tokens} tok | "
        f"generati: {generated}/{max_tokens} tok | "
        f"stop: {reason} | {seconds:.1f}s"
    )

    if not content:
        raise OllamaError(
            f"Risposta vuota. Motivo: {reason}. "
            f"Token generati: {generated}."
        )

    return {
        "content": content,
        "truncated": reason == "length",
        "done_reason": reason,
        "eval_count": generated,
        "prompt_eval_count": prompt_tokens,
        "seconds": seconds
    }