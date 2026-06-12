# Memory protocol — how the agent learns

Two stores, both committed to git so the agent improves across machines and sessions:

1. **`memory/lessons/*.md`** — wiki-linked markdown notes. One lesson per file.
2. **`memory/generations.jsonl`** — append-only log: one JSON line per completed run.

## When to write a lesson

After EVERY run where any of these happened:
- User rating ≤ 3, or the user gave a correction/preference ("arrows too thin",
  "always use the blueprint style for visuals", "our firewalls are Fortinet not Palo Alto").
- An audit gate needed >2 rounds to pass (the root cause is a lesson).
- A new icon recipe, layout trick, or image-prompt style was verified to work.

## Lesson file format

`memory/lessons/<kebab-slug>.md`:

```markdown
# <Title>

- **Type:** preference | correction | recipe | pitfall
- **Source:** run <run_id> (<date>), user rating <n>
- **Status:** active

<The lesson — what to do / avoid, concrete values (colors, px, style strings).>

Related: [[other-lesson-slug]], [[another-one]]
```

Rules:
- One fact per file. Update an existing note instead of duplicating; if a lesson is
  later proven wrong, set `Status: superseded` and link the replacement — don't delete.
- `[[wiki-links]]` use the target file's slug. Link liberally; a link to a not-yet-written
  note marks future work.
- After writing, add one line to `memory/MEMORY.md`:
  `- [Title](lessons/<slug>.md) — one-line hook`
- If a lesson contradicts `LLD-LESSONS-LEARNED.md` or `skill/SKILL.md`, the lesson wins
  for this user; propose editing the playbook in the same turn.

## generations.jsonl schema (one line per run)

```json
{
  "run_id": "2026-06-12-splunk-hybrid-01",
  "date": "2026-06-12",
  "brief_summary": "Splunk Cloud hybrid SIEM, 2 on-prem sites + SaaS sources",
  "layout": "hub-and-spoke",
  "outputs": {"drawio": "...", "png": "...", "svg": "...", "pdf": "...", "visual": "..."},
  "imagegen": {"provider": "openai", "style": "isometric 3D", "prompt_file": "..."},
  "audits": {
    "lint_errors": 0,
    "vision_rounds": 2,
    "completeness": "pass",
    "polish_score": 9,
    "adversarial_findings": 3,
    "adversarial_fixed": 2
  },
  "user_rating": 4,
  "user_feedback": "great, but legend font too small",
  "lessons_written": ["legend-font-size"]
}
```

Read the LAST 5 entries at the start of every run (CLAUDE.md step 0). Trends to act on:
same feedback twice → it's a standing rule, write the lesson and apply unprompted;
ratings declining → re-read all active lessons before generating.

## Scaling note

This stays grep-able to a few hundred notes. If `lessons/` ever exceeds ~500 files,
add an embedding index (e.g. sqlite-vec) over the lesson bodies — the file format above
needs no change.
