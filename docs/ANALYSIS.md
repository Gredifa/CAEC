# CAEC Experimental Analysis v0.1

## Benchmark Overview

Benchmark file:

- results_axvix_v0.1.jsonl

Model:

- tinyllama-1.1b-chat-v1.0

Generation parameters:

- temperature: 0.1
- top_p: 0.9
- repeat_penalty: 1.1
- seed: 42
- max_tokens: 1024

Total prompts executed:

- 200

Execution integrity:

- Empty responses: 0
- Explicit runner errors: 0

---

## Early Observations

Observed strengths:

- correct short factual answers appear in multiple cases.
- no empty generations.
- stable batch execution.

Observed weaknesses:

- verbosity inflation in simple factual prompts.
- tendency toward unnecessary elaboration.
- possible contamination between factual answering and narrative completion.

Example:

Prompt:

Who wrote Don Quixote?

Expected minimal answer:

Miguel de Cervantes.

Observed behavior:

extended multi-paragraph response with narrative expansion.

---

## Current Experimental Limitation

No formal baseline comparison with and without CAEC rules has yet been completed.

Therefore:

current observations are exploratory.

Causal performance claims remain premature.


---

## Candidate Findings

The current TinyLlama benchmark suggests several candidate behaviors requiring deeper validation.

Candidate observation A:

simple factual prompts can trigger excessive elaboration.

Possible consequence:

higher opportunity surface for factual drift or hallucination contamination.

Candidate observation B:

the model does not appear naturally optimized for calibrated abstention.

Example behavior:

when asked how an assistant should react under insufficient certainty,
responses tend toward continued answering strategies rather than explicit bounded uncertainty.

Candidate observation C:

stable execution does not imply epistemic reliability.

A benchmark can complete successfully while still producing overconfident, verbose, or weakly grounded outputs.

These observations remain provisional.

Formal scoring and baseline comparison remain pending.
