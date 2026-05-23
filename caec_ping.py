import requests

URL = "http://127.0.0.1:1234/v1/chat/completions"

SYSTEM = """Eres CAEC-lite.

Reglas:
1. No inventes datos.
2. Si no sabes algo, responde EXACTAMENTE:
No tengo ese dato.
3. Responde breve.
4. Español solamente.
"""

payload = {
    "model": "qwen2.5-3b-instruct",
    "messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "¿Cuál es la capital de Francia?"}
    ],
    "temperature": 0.0,
    "max_tokens": 50
}

r = requests.post(URL, json=payload)

print(r.json()['choices'][0]['message']['content'])
