# LLD-Agent v2

A **Claude Code agent setup** that turns an architecture brief into **leadership-grade
Low-Level Design deliverables** — and gets better with every run.

Every run produces two outputs:

| Output | What it's for |
|---|---|
| **`.drawio` + PNG/SVG/PDF** | Engineering source of truth — precise topology, ports, protocols, legend. Editable in draw.io. |
| **AI-generated leadership visual** | Polished isometric/stylized render for executive decks — via OpenAI `gpt-image-1` or Google Gemini image (your choice). |

Nothing ships until it passes **five audit gates**: structural lint → vision self-check →
completeness vs. the brief → executive-polish rubric (≥9/10) → adversarial subagent review.

## Quick start

```bash
git clone https://github.com/narisree/LLD-Agent && cd LLD-Agent

# 1. draw.io desktop (the export engine)
brew install --cask drawio          # macOS; Windows/Linux: github.com/jgraph/drawio-desktop/releases

# 2. image-gen key(s) — either or both
export OPENAI_API_KEY=...           # for gpt-image-1
export GEMINI_API_KEY=...           # for Gemini image

# 3. run Claude Code here and describe your architecture
claude
> Build an LLD for a hybrid Splunk Cloud SIEM: branch site, HQ data center,
> Azure + O365 + CrowdStrike sources, SOAR and ServiceNow downstream.
```

`CLAUDE.md` is auto-loaded and drives the whole pipeline: memory recall → clarify →
generate → 5 audit gates → your review → final exports → leadership visual → rating.

## How it self-improves

After every run the agent asks you for a **1–5 rating and feedback**, then:

- logs the run + audit scores to `memory/generations.jsonl`
- writes corrections/preferences as wiki-linked notes in `memory/lessons/`
  (indexed in `memory/MEMORY.md`)
- recalls all of it at the start of the next run — your feedback becomes a standing rule

Everything is plain markdown + JSONL, committed to git: human-auditable, portable,
no infra. Protocol: [memory/PROTOCOL.md](memory/PROTOCOL.md).

## Repo map

```
CLAUDE.md                  ← the orchestrator (Claude Code auto-loads this)
audits/AUDIT-PIPELINE.md   ← the five quality gates + rubrics
imagegen/
  generate_visual.py       ← pluggable image-gen adapter (openai | google), stdlib-only
  prompt-recipes.md        ← prompt templates & styles for executive visuals
memory/
  MEMORY.md                ← lesson index (loaded every run)
  PROTOCOL.md              ← learning/rating protocol + generations.jsonl schema
  lessons/                 ← wiki-linked lesson notes
  generations.jsonl        ← append-only run log with ratings
skill/                     ← the draw.io engine (generation, shapesearch, validate,
                             export, repair) — see skill/SKILL.md
templates/                 ← finished SIEM LLDs + shape library to copy from
LLD-LESSONS-LEARNED.md     ← the core playbook: layouts, icon recipes, routing rules
README-LLD-AGENT.md        ← v1 notes on the skill/ + templates/ folders
```

## Generating a visual manually

```bash
python3 imagegen/generate_visual.py --provider openai --prompt-file prompt.txt --out visual.png
python3 imagegen/generate_visual.py --provider google --prompt "..." --out visual.png
```
