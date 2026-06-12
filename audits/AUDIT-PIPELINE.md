# Audit Pipeline — five gates, all mandatory

Deliverables go to senior leadership. A diagram that fails ANY gate does not ship.
Run gates in order; a fix at any gate re-runs that gate (and gate 1) before moving on.

---

## Gate 1 — Structural lint (deterministic)

```bash
python3 skill/scripts/validate.py <name>.drawio
```

- **Pass:** `0 error(s)`. Warnings about zone-background ↔ child overlaps are expected
  and harmless (playbook §6).
- Checks: dangling edges, duplicate/reserved ids, broken parents, self-closing edge cells.

## Gate 2 — Vision self-check (up to 4 rounds)

Export a preview (`--width 2000`, **no `-e`**), read the PNG, check:

| Check | Fix |
|---|---|
| Overlapping shapes | Shift apart ≥200px |
| Clipped/colliding labels | Widen shape, shorten label, or move neighbor |
| Arrows not visually connecting | Verify source/target ids; pin entry/exit points |
| Edge crossing an unrelated shape | Waypoints through a corridor (playbook §4) |
| Stacked edges on one perimeter point | Distribute exitX/entryX (0.25 / 0.5 / 0.75) |
| Off-canvas or orphaned shapes | Move into its zone; every node needs ≥1 edge |

For large canvases, crop regions and inspect crops — full-canvas thumbnails hide label
collisions. (macOS/Linux: `python3 -c "from PIL import Image; ..."` or `sips`; Windows:
System.Drawing snippet in playbook §0.) Delete crops when done.

## Gate 3 — Completeness audit (against the brief)

Build a checklist FROM THE BRIEF, then verify each item against the XML + PNG:

- [ ] Every named component has a node (and components implied by the architecture —
      e.g. a forwarder between sources and SIEM — are present).
- [ ] Every node has ≥1 edge; no orphans. Unstated connections get the obvious one
      (playbook §7) rather than dangling.
- [ ] Every edge labeled with protocol + port (e.g. `Syslog UDP 514`, `HTTPS 443`).
- [ ] Edge colors follow the traffic-type convention AND the Legend lists exactly the
      colors used — no extra rows, none missing.
- [ ] Port/Protocol table rows match the edges drawn.
- [ ] Zones labeled with name + CIDR where applicable, plus subscription/resource-group
      (cloud) or site (on-prem) context in the zone caption.
- [ ] **Org-grade node detail:** every node carries implementation-level identifiers —
      hostname/IP (on-prem), resource name + region (cloud), product/version or plan
      where relevant. A box that says only "Server" or "Key Vault" fails this gate.
- [ ] Title block: diagram title, environment, version, date, status/classification.
- [ ] **Document Control block** present: version history rows (version, date, author,
      change summary, approver).

Report the checklist with ✔/✘ per item; fix every ✘.

## Gate 4 — Executive-polish rubric (min 9/10)

Score the preview PNG 0–10; each line costs up to the points shown if violated:

| Criterion | Pts |
|---|---|
| Alignment: nodes snap to the grid, columns/rows visually straight, children centered under parents | 2 |
| Typography: ≤2 font sizes per band, no clipped text, consistent bold usage, readable at 100% zoom | 2 |
| Whitespace: zones don't touch, corridors clear, no cramped clusters or large dead areas | 2 |
| Consistency: same node type = same size/style everywhere; brand colors correct; edge weights consistent by traffic type | 2 |
| Framing: title band, legend, port table, notes strip present and aligned; canvas balanced (no lopsided weight) | 2 |

**Pass at ≥9.** Below that: fix the cheapest deductions first, re-export, re-score.
Max 3 rounds, then show the user with the remaining deductions stated honestly.

## Gate 5 — Adversarial review (subagent)

Spawn a fresh subagent with ONLY: the original brief, the preview PNG path, and this prompt:

> You are a principal security architect reviewing a junior's LLD before it goes to the VP.
> Your job is to find every flaw: missing components, wrong/implausible ports or protocols,
> data flows that make no architectural sense, visual sloppiness, anything a sharp executive
> would question. Read the PNG. Return a numbered list of concrete findings with locations.
> Finding nothing is a failure mode — look harder before concluding the diagram is clean.

Triage findings: fix legitimate ones (re-running gates 1–2 after edits), explicitly
dismiss false positives with a one-line reason. Record findings + dispositions for the
`generations.jsonl` entry.

---

## Logging

Each run records per-gate results (rounds used, final score, adversarial finding count)
in the `audits` field of the `memory/generations.jsonl` entry — see `memory/PROTOCOL.md`.
