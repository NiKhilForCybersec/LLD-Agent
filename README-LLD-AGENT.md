# LLD Agent

Self-contained toolkit for building **enterprise security / SIEM hybrid Low-Level Design
(LLD) network diagrams** as `.drawio` → PNG/SVG/PDF. Trimmed down from the full drawio-skill
to only what an LLD needs — no ERD/UML/ML/code-graph/AI-logo/style-preset assets, no Chinese
docs, no license/readme boilerplate.

## Start here
1. **`LLD-LESSONS-LEARNED.md`** — the playbook. Read this first. Workflow, layout strategy,
   verified icon recipes, edge color code, routing rules, and the gotchas already solved.
2. **`skill/SKILL.md`** — the underlying draw.io generation/export workflow + XML reference.
3. **`templates/`** — finished LLDs to copy structure/styles from.

## Folder layout
```
LLD agent/
├── README-LLD-AGENT.md          ← this file
├── LLD-LESSONS-LEARNED.md       ← the playbook (read first)
├── skill/                        ← the draw.io engine, LLD-relevant parts only
│   ├── SKILL.md
│   ├── data/                     ← shape-index.json.gz (10k+ shapes; required by shapesearch)
│   ├── references/
│   │   ├── diagram-types.md      ← "Architecture Diagram" preset is the LLD one
│   │   ├── shapes.md             ← shape vocabulary cheat-sheet
│   │   ├── autolayout.md         ← for large/auto-placed graphs (>~15 nodes)
│   │   └── troubleshooting.md
│   └── scripts/
│       ├── shapesearch.py        ← find the exact style= for any vendor icon
│       ├── validate.py           ← structural lint before export
│       ├── repair_png.py         ← fix truncated IEND after every  -e  PNG export
│       ├── encode_drawio_url.py  ← browser fallback if CLI is unavailable
│       └── autolayout.py         ← Graphviz-based placement (needs `dot`)
└── templates/                    ← copy-from examples + SIEM shape library
    ├── splunk-cloud-hybrid-lld.drawio (+ .png)   ← hub-and-spoke (central SIEM)
    ├── google-secops-hybrid-lld.drawio (+ .png)  ← linear 4-zone layout
    ├── google-secops-lld.drawio (+ .png)
    ├── siem-shapes-template.drawio               ← branded SIEM icons, embedded SVG
    ├── siem-shapes-library.drawiolib / .xml      ← reusable shape library for draw.io
    └── embed_direct.py / embed_icons.py / fix_icons.py  ← embed vendor brand icons
```

## Typical run (Windows, draw.io desktop CLI)
```powershell
$d = "C:\Program Files\draw.io\draw.io.exe"
$b = ".\my-new-lld"                       # no extension
python ".\skill\scripts\validate.py" "$b.drawio"                       # 0 errors required
& $d -x -f png --width 2400 -o "$b.png" "$b.drawio" 2>$null | Out-Null  # preview (NO -e)
# ...self-check the PNG, edit, repeat...
& $d -x -f png -e -s 2 -o "$b.drawio.png" "$b.drawio" 2>$null | Out-Null
python ".\skill\scripts\repair_png.py" "$b.drawio.png"                 # required after -e PNG
```
Full command set + the region-crop self-check trick are in `LLD-LESSONS-LEARNED.md §0`.

## What was intentionally left out
ERD/UML/sequence/ML demo assets, code-import visualizers (`pyimports`/`jsimports`/`goimports`/
`rustimports`/`pyclasses`), AI/LLM brand-logo tooling (`aiicons.py`, `lobe-icons.json`),
style-preset feature (`styles/`, `style-presets.md`, `style-extraction.md`), all `docs/`,
all `*_CN.*` Chinese files, `LICENSE`, `README.md`, `tests/`, and CI config.

## Notes
The icon-embed helpers (`templates/embed_direct.py`, `fix_icons.py`) resolve their
`TEMPLATE` path relative to the script (`os.path.dirname(__file__)/siem-shapes-template.drawio`),
so they work as-is and survive the folder being moved/renamed — just keep each script next to
`siem-shapes-template.drawio`. `embed_icons.py` only prints base64 data-URIs and takes no path.
