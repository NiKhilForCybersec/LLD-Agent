# Leadership visuals: describe shape, not labels

- **Type:** recipe
- **Source:** seeded at v2 setup (2026-06-12)
- **Status:** active

When writing prompts for `imagegen/generate_visual.py`, describe the architecture's
zones, focal point, and flow direction — never ask for exact labels, IP ranges, or port
numbers. Image models garble dense text. Allow at most 3–5 short zone titles; if any
come out garbled, regenerate with "no text at all". Template and styles:
`imagegen/prompt-recipes.md`.

Related: [[icon-recipes-pointer]]
