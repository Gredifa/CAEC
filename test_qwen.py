import requests

url = "http://127.0.0.1:1234/v1/chat/completions"

payload = {
    "model": "qwen2.5-3b-instruct",
    "messages": [
        {"role": "system", "content": "Responde breve."},
        {"role": "user", "content": "¿Qué es Linux Mint en 10 palabras?"}
    ],
    "temperature": 0.0,
    "max_tokens": 50
}

r = requests.post(url, json=payload)

print(r.json()['choices'][0]['message']['content'])
