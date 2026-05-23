# CAEC Findings

Author: Gregory Díaz

## Pilot Results

Initial experiments revealed a visible trade-off between:

- hallucination suppression
- answer coverage

---

### Successful outputs

BRB → Be Right Back

LOL → Laughing Out Loud

Paris → Capital of France

---

### Failure cases

NGL:

Incorrect outputs observed:

- no gruffly
- not good luck

LFG:

Incorrect output observed:

- Let's Find Good

---

### Calibration Effect

After tightening prompt control:

Hallucinations decreased.

However:

abstention frequency increased.

Observed examples:

"What does NGL mean?"

↓

"No tengo ese dato."

---

## Preliminary Conclusion

Small local models appear capable of improved behavioral restraint.

However.

Reducing hallucination pressure may introduce increased abstention behavior.

Further benchmarking required.
