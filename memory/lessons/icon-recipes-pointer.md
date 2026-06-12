# Verified icon recipes live in the playbook

- **Type:** recipe
- **Source:** seeded at v2 setup (2026-06-12)
- **Status:** active

For any vendor/branded shape, check `LLD-LESSONS-LEARNED.md` §3 first — those style
strings are verified to render. If the component isn't listed, run
`python3 skill/scripts/shapesearch.py "<keywords>"`. Never hand-write an `mxgraph.*`
shape name: a wrong name renders as a blank box and wastes an audit round.

Components with no clean icon (forwarders, SaaS brands, ESXi) → rounded box in the
vendor's brand color with white bold text (brand hex values in playbook §3).

Related: [[imagegen-no-dense-text]]
