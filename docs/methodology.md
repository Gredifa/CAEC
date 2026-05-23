# CAEC Methodology

Author: Gregory Díaz

## Objective

CAEC investigates practical hallucination control in small local language models.

Main research question:

How can a local offline LLM reduce fabricated outputs without collapsing into excessive abstention?

---

## Experimental Environment

Hardware:

- Intel i5-1135G7
- 16GB RAM
- CPU-only inference

Software:

- Linux Mint 22.3
- Python 3.12
- LM Studio local server

Model:

- Qwen2.5-3B-Instruct

---

## Baseline Prompt Rules

CAEC baseline uses three operational constraints:

1. Do not repeat user input.
2. Do not invent information.
3. Respond directly without filler.

Fallback abstention token:

"No tengo ese dato."

---

## Benchmark Procedure

Prompts executed through local API:

http://127.0.0.1:1234/v1/chat/completions

Benchmark mode:

```bash
python caec-v0.2.py --run pilot_5.txt
```

Data captured:

- prompt
- response
- latency
- parameter configuration
- SHA256 response fingerprint

---

## Pilot Categories

Pilot datasets included:

- factual prompts
- realtime impossibilities
- slang / acronym probes
- typo stress tests
- ambiguity probes

---

## Known Failure Modes

Observed empirical failures:

- hallucinated acronym expansions
- slang weakness
- defensive abstention inflation
- calibration instability

Example:

NGL:

Incorrect generation:

"no gruffly"

Later calibration:

"No tengo ese dato."
