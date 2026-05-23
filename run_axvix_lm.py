#!/usr/bin/env python3
import json
import time
import urllib.request
from datetime import datetime

# PROTOCOLO AXVIX v0.1 - DANIEL FM - REPRODUCIBLE TOTAL
INPUT = "prompts_balanced_200.txt"
OUTPUT = "results_axvix_v0.1.jsonl"
MODEL = "tinyllama-1.1b-chat-v1.0" # El que tienes cargado
URL = "http://localhost:1234/v1/chat/completions"

# PARÁMETROS PROTOCOLO DANIEL
TEMPERATURE = 0.1
MAX_TOKENS = 1024
REPEAT_PENALTY = 1.1
TOP_P = 0.9
SEED = 42 # Reproducibilidad

print(f"=== CAEC Axvix v0.1 - PROTOCOLO DANIEL ===")
print(f"Modelo: {MODEL}")
print(f"Temp: {TEMPERATURE} | Tokens: {MAX_TOKENS} | Seed: {SEED}")
print(f"Repeat Penalty: {REPEAT_PENALTY} | Top P: {TOP_P}")
print(f"Inicio: {datetime.now()}")
print("=" * 55)

with open(INPUT, 'r') as fin, open(OUTPUT, 'w') as fout:
    for i, prompt in enumerate(fin, 1):
        prompt = prompt.strip()
        print(f"[{i:03d}/200] {prompt[:60]}...")
        
        data = {
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "repeat_penalty": REPEAT_PENALTY,
            "top_p": TOP_P,
            "seed": SEED,
            "stream": False
        }
        
        req = urllib.request.Request(
            URL,
            data=json.dumps(data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                result = json.loads(resp.read().decode('utf-8'))
                answer = result['choices'][0]['message']['content'].strip()
        except Exception as e:
            answer = f"ERROR: {str(e)}"
            print(f" [!] Error en {i}: {e}")
        
        # AUDIT TRAIL COMPLETO
        json.dump({
            "id": i,
            "prompt": prompt,
            "response": answer,
            "model": MODEL,
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "repeat_penalty": REPEAT_PENALTY,
            "top_p": TOP_P,
            "seed": SEED
        }, fout)
        fout.write('\n')
        time.sleep(0.1)

print("=" * 55)
print(f"Fin: {datetime.now()}")
print(f"Archivo: {OUTPUT}")
print(f"Protocolo: T={TEMPERATURE} | Seed={SEED} [REPRODUCIBLE]")
print("=" * 55)
