# CAEC Setup Guide

This document describes a minimal reproducible local setup for running CAEC experiments.

## Tested Environment

Hardware:

- Intel i5-1135G7
- 16GB RAM
- CPU-only inference

Operating System:

- Linux Mint

---

## Python Environment

Create virtual environment:

```bash
python3 -m venv caec_venv
```

Activate environment:

```bash
source caec_venv/bin/activate
```

Install minimal dependency set:

```bash
pip install requests
```

Optional dependency freeze:

```bash
pip freeze > requirements.txt
```

---

## LM Studio Configuration

Run a local LM Studio server.

Example endpoint:

```txt
http://127.0.0.1:1234/v1/chat/completions
```

Example tested model:

- tinyllama-1.1b-chat-v1.0
- qwen2.5-3b-instruct

---

## Running Experiments

Example benchmark execution:

```bash
python run_axvix_lm.py
```

Example shell execution:

```bash
bash run_axvix.sh
```

---

## Experimental Notes

Recommended reproducibility parameters:

- temperature = 0.1
- top_p = 0.9
- repeat_penalty = 1.1
- seed = 42

Parameter variations should be documented when changed.


---

## Reproducibility Reminder

Experimental conclusions should always document:

- model name
- model version
- prompt architecture version
- generation parameters
- hardware environment
- benchmark dataset used

Reproducibility is part of the CAEC philosophy.
