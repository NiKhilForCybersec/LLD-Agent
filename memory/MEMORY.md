# Memory index

One line per lesson. Loaded at the start of every run (CLAUDE.md step 0).
Full protocol: [PROTOCOL.md](PROTOCOL.md). Core playbook: [../LLD-LESSONS-LEARNED.md](../LLD-LESSONS-LEARNED.md).

## Lessons

- [Verified icon recipes live in the playbook](lessons/icon-recipes-pointer.md) — never guess mxgraph.* names; playbook §3 first, then shapesearch.py
- [Leadership visuals: describe shape, not labels](lessons/imagegen-no-dense-text.md) — image models garble dense text; zone titles only
- [draw.io html labels strip <placeholder> tokens](lessons/drawio-html-strips-angle-brackets.md) — use {name} not &lt;name&gt; in labels
- [Visuals must look like a diagram, not isometric art](lessons/visual-style-diagram-not-isometric.md) — flat 2D Microsoft-docs style is the default
- [Zone headers: rounded swimlane, never rect + header bar](lessons/zone-headers-use-swimlane.md) — square header bars poke out of rounded zones
- [LLDs must carry org-grade detail](lessons/org-grade-density-required.md) — hostnames/IPs/resource names + doc-control block; AI visual is cover art only
- [Large LLDs: generate programmatically](lessons/generate-large-llds-programmatically.md) — v()/e() helper script, lanes as data, labels-on-top for icons
- [AI visuals rated 3/10 vs draw.io — ceiling + technique tree](lessons/imagegen-ratings-and-limits.md) — ref-image restyle for structure; draw.io is the quality lever
- [Always export with -b 20](lessons/export-border-required.md) — zero-border exports clip zone strokes
- [Image gen: auto-select newest gpt-image model](lessons/openai-best-model-auto.md) — gpt-image-2 via auto; small labels still mutate
- [Latest official icons via icons/ pipeline](lessons/official-icon-pipeline.md) — fetch_icons.py + build_styles.py; Azure=official SVGs, AWS=aws4, SaaS=brand boxes
- [Default theme: plain corporate](lessons/plain-corporate-theme.md) — monochrome base, icons are the color, 2 muted edge accents; overrides playbook §2 palette
