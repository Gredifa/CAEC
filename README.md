# CAEC
## Controlled Abstention & Error Control

**Author:** Gregory Díaz

Experimental research prototype for studying hallucination, abstention behavior, and prompt control in local LLM environments.

Built and tested on a local offline Linux Mint environment using CPU-only consumer hardware.

---

## Project Goal

CAEC explores a practical question:

> How can a local LLM reduce fabricated answers without becoming excessively abstention-heavy?

The project studies behavioral trade-offs between:

- factual correctness
- hallucination suppression
- defensive abstention
- response utility

using reproducible local benchmarking.

---

## Environment

Test environment used during development:

- OS: Linux Mint 22.3
- CPU: Intel Core i5-1135G7
- RAM: 16GB
- Runtime: Python 3.12
- Inference: LM Studio local server
- Model: Qwen2.5-3B-Instruct
- Mode: Offline / CPU-only

---

## Core CAEC Rules

System prompt baseline:

1. Do not repeat what the user already said.
2. Do not invent data. If uncertain, answer: "No tengo ese dato."
3. Respond directly without filler.

---

## Early Findings

Initial pilot experiments revealed a measurable trade-off:

Lower hallucination tendency often produced higher abstention behavior.

Observed examples:

### Correct responses

- BRB → Be Right Back
- LOL → Laughing Out Loud
- ASAP → As Soon As Possible
- Capital of France → Paris

### Failure cases

Observed weaknesses appeared in:

- slang acronyms
- informal language
- colloquial phrasing
- ambiguous prompts

Example:

NGL produced incorrect generations such as:

- "no gruffly"
- "not good luck"

while later prompt calibration increased abstention frequency.

---

## Repository Structure

```text
CAEC/
│
├── caec-v0.2.py
├── README.md
├── pilot_5.txt
├── slang_probe.txt
├── docs/
│   ├── methodology.md
│   └── findings.md
│
└── CAEC-Benchmarks/
```

---

## Quick Start

Activate environment:

```bash
source caec_venv/bin/activate
```

Test server connection:

```bash
python caec-v0.2.py --test
```

Run benchmark:

```bash
python caec-v0.2.py --run pilot_5.txt
```

---

## Status

Research prototype.

Work in progress.

Reproducible local experimentation encouraged.
