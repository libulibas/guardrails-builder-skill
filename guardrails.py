"""guardrails-builder-skill implementation."""
import functools, re
PII = [(re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"), "[EMAIL]"),
       (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[SSN]")]

class GuardrailError(Exception): pass

class Guardrails:
    def __init__(self, max_input=8000, max_output=20000, block_patterns=None,
                 banned_output=None, pii_redact=True):
        self.mi, self.mo = max_input, max_output
        self.block = [re.compile(p, re.I) for p in (block_patterns or [])]
        self.banned = [re.compile(p, re.I) for p in (banned_output or [])]
        self.pii = pii_redact
    def check_input(self, t):
        if len(t) > self.mi: raise GuardrailError("input too long")
        for p in self.block:
            if p.search(t): raise GuardrailError(f"blocked: {p.pattern}")
        if self.pii:
            for p, r in PII: t = p.sub(r, t)
        return t
    def check_output(self, t):
        if not t or not t.strip(): raise GuardrailError("empty output")
        if len(t) > self.mo: raise GuardrailError("output too long")
        for p in self.banned:
            if p.search(t): raise GuardrailError(f"banned: {p.pattern}")
        return t
    def protect(self, fallback="I can't help with that."):
        def deco(fn):
            @functools.wraps(fn)
            def w(prompt, *a, **k):
                try:
                    return self.check_output(fn(self.check_input(prompt), *a, **k))
                except Exception as e:
                    print(f"[guardrails] {e} -> fallback"); return fallback
            return w
        return deco
