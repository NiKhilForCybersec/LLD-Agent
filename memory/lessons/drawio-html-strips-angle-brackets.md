# draw.io html=1 labels strip <placeholder> tokens

- **Type:** pitfall
- **Source:** run 2026-06-12-sentinel-custom-logs-01, adversarial+vision audit
- **Status:** active

In any cell with `html=1`, an escaped `&lt;name&gt;` placeholder (e.g. `<dce>`, `<vault>`)
is parsed as an unknown HTML tag and silently dropped from the rendered label —
".vault.azure.net" instead of "<vault>.vault.azure.net". Use `{name}` notation for
placeholders in labels. Double-escaping (`&amp;lt;`) works but is fragile.

Related: [[icon-recipes-pointer]]
