# guardrails-builder-skill

Claude Skill: Adds input validation, output safety, and fallback layers to AI pipelines.

## Install

```bash
pip install -r requirements.txt
cp .env.example .env
```

## Use as a Claude Skill

Copy this folder into your Claude skills dir (e.g. `~/.claude/skills/guardrails-builder-skill`). Claude reads `SKILL.md` and invokes it when the task matches.

## Files
- `SKILL.md` — skill manifest
- implementation `.py` — working code
- `example.py` — runnable demo

Model: `claude-sonnet-4-20250514`.

## License

MIT
