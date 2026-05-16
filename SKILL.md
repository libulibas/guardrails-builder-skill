---
name: guardrails-builder-skill
description: Adds input validation, output safety, and fallback layers to AI pipelines.
---

# guardrails-builder-skill

Adds input validation, output safety, and fallback layers to AI pipelines.

## When Claude should use this
When hardening an LLM feature against injection, PII, or unsafe output.

## Usage

```python
from guardrails import Guardrails
g=Guardrails(block_patterns=['ignore previous'])
@g.protect()
def f(p): return p
print(f('hi a@b.com'))
```

Run the example: `python example.py`
