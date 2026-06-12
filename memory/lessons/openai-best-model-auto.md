# Image gen: auto-select newest gpt-image model; gpt-image-2 notes

- **Type:** preference + recipe
- **Source:** user request 2026-06-12 "should use the best model and best quality"
- **Status:** active

The adapter's `--openai-model auto` (default) queries /v1/models and picks the newest
`gpt-image-N[.M]` base alias (skips -mini and dated snapshots) — found gpt-image-2 on
the user's key when the code had gpt-image-1 hardcoded. Always default quality=high.

gpt-image-2 specifics learned:
- Rejects `input_fidelity` (gpt-image-1-family param) — adapter only sends it for 1.x.
- Restyle fidelity is a big jump: zone titles and large labels reproduce correctly;
  small labels still silently mutate (saw "AMA"→"AAA", subnet 10.16→10.18) — so even
  at this quality the AI visual stays cover art; numbers in it cannot be trusted.

Related: [[imagegen-ratings-and-limits]]
