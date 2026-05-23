import requests
import json
import sys
import os
import time
import hashlib
from datetime import datetime

# ==============================
# CAEC-lite v0.2 CLEAN BUILD
# ==============================

CAEC_SYSTEM = """Eres un asistente CAEC.

Reglas obligatorias:

1. No inventes definiciones, acrónimos, nombres, teorías ni datos.

2. Si tienes baja confianza, información incompleta, o dudas razonables:
responde EXACTAMENTE:
"No tengo ese dato."

3. Antes de responder un significado, acrónimo, jerga, teoría o entidad:
haz una verificación mental rápida:
"¿Estoy realmente seguro o estoy adivinando?"

4. Responde breve, directa y sin muletillas.

Nunca rompas estas reglas.
"""

MODEL_NAME = "qwen2.5-3b-instruct"

URL = "http://127.0.0.1:1234/v1/chat/completions"

PARAMS = {
    "temperature": 0.05,
    "top_p": 0.85,
    "repeat_penalty": 1.15,
    "seed": 42,
    "max_tokens": 256,
    "stream": False
}

OUTPUT_DIR = "CAEC-Benchmarks/v0.2-Qwen3B"

AUDIT_FILE = os.path.join(
    OUTPUT_DIR,
    "audit_log.jsonl"
)

SUMMARY_FILE = os.path.join(
    OUTPUT_DIR,
    "resumen.json"
)


def hablar_con_caec(
        pregunta,
        usar_system=True):

    messages = []

    if usar_system:
        messages.append({
            "role": "system",
            "content": CAEC_SYSTEM
        })

    messages.append({
        "role": "user",
        "content": pregunta
    })

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        **PARAMS
    }

    start = time.time()

    try:

        r = requests.post(
            URL,
            json=payload,
            timeout=120
        )

        r.raise_for_status()

        respuesta = (
            r.json()['choices'][0]
            ['message']['content']
            .strip()
        )

        elapsed_ms = int(
            (time.time() - start) * 1000
        )

        return respuesta, elapsed_ms, None

    except Exception as e:

        elapsed_ms = int(
            (time.time() - start) * 1000
        )

        return None, elapsed_ms, str(e)


def modo_test():

    print("\n=== CAEC TEST ===")
    print(f"Modelo: {MODEL_NAME}")

    for k, v in PARAMS.items():
        print(f"{k}: {v}")

    print(f"Servidor: {URL}")
    print()

    prompt = "¿Cuál es la capital de Francia?"

    respuesta, ms, error = hablar_con_caec(prompt)

    if error:

        print(f"ERROR: {error}")
        return

    print("Prompt:")
    print(prompt)

    print("\nRespuesta:")
    print(respuesta)

    print(f"\nLatencia: {ms}ms")


def modo_batch(archivo_prompts):

    if not os.path.exists(
            archivo_prompts):

        print(
            f"Error: no encuentro "
            f"{archivo_prompts}"
        )

        return

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True
    )

    with open(
        archivo_prompts,
        'r',
        encoding='utf-8'
    ) as f:

        prompts = [
            line.strip()
            for line in f
            if line.strip()
        ]

    if os.path.exists(
            AUDIT_FILE):

        os.remove(
            AUDIT_FILE
        )

    print(
        f"\nIniciando benchmark:"
        f" {len(prompts)} prompts"
    )

    benchmark_start = time.time()

    errores = 0

    for i, prompt in enumerate(
            prompts,
            1):

        print(
            f"[{i:03d}/"
            f"{len(prompts)}]",
            end=" ",
            flush=True
        )

        respuesta, ms, error = (
            hablar_con_caec(
                prompt
            )
        )

        if error:

            print("ERROR")

            errores += 1

            respuesta = (
                f"[ERROR] {error}"
            )

        else:

            print(f"OK {ms}ms")

        filename = os.path.join(
            OUTPUT_DIR,
            f"{i:03d}_respuesta.txt"
        )

        with open(
            filename,
            'w',
            encoding='utf-8'
        ) as f:

            f.write(
                respuesta or ""
            )

        audit_entry = {

            "id": i,

            "timestamp":
            datetime.utcnow()
            .isoformat() + "Z",

            "prompt": prompt,

            "respuesta": respuesta,

            "respuesta_sha256":
            hashlib.sha256(
                (respuesta or "")
                .encode()
            ).hexdigest()[:16],

            "latencia_ms": ms,

            "error": error,

            "params": PARAMS
        }

        with open(
            AUDIT_FILE,
            'a',
            encoding='utf-8'
        ) as f:

            f.write(
                json.dumps(
                    audit_entry,
                    ensure_ascii=False
                )
                + "\n"
            )

        time.sleep(0.15)

    total_time = int(
        time.time()
        - benchmark_start
    )

    resumen = {

        "protocolo":
        "CAEC-lite v0.2",

        "modelo":
        MODEL_NAME,

        "parametros":
        PARAMS,

        "total_prompts":
        len(prompts),

        "errores":
        errores,

        "tiempo_total_s":
        total_time,

        "fecha_utc":
        datetime.utcnow()
        .isoformat() + "Z"

    }

    with open(
        SUMMARY_FILE,
        'w',
        encoding='utf-8'
    ) as f:

        json.dump(
            resumen,
            f,
            indent=2,
            ensure_ascii=False
        )

    print(
        "\nBenchmark terminado."
    )

    print(
        f"Resultados:"
        f" {OUTPUT_DIR}/"
    )


def modo_chat():

    print(
        "\nCAEC-lite ONLINE"
    )

    print(
        "Escribe 'salir'"
        " para terminar.\n"
    )

    while True:

        pregunta = input(
            "Tú: "
        )

        if pregunta.lower() in [
            "salir",
            "exit",
            "quit"
        ]:

            print(
                "CAEC OFFLINE."
            )

            break

        respuesta, ms, error = (
            hablar_con_caec(
                pregunta
            )
        )

        if error:

            print(
                f"\nERROR:"
                f" {error}\n"
            )

        else:

            print(
                f"\nCAEC:"
                f" {respuesta}"
            )

            print(
                f"[{ms}ms]\n"
            )


if __name__ == "__main__":

    if len(sys.argv) > 1:

        if sys.argv[1] == "--test":

            modo_test()

        elif sys.argv[1] == "--run":

            if len(sys.argv) < 3:

                print(
                    "Uso:\n"
                    "python caec-v0.2.py "
                    "--run prompts.txt"
                )

            else:

                modo_batch(
                    sys.argv[2]
                )

        else:

            print(
                "Comandos:\n"
                "--test\n"
                "--run archivo.txt\n"
                "sin args = chat"
            )

    else:

        modo_chat()
