# Zone headers: rounded swimlane, never rect + header bar

- **Type:** correction
- **Source:** run 2026-06-12-sentinel-custom-logs-01, user feedback "rectangular heading came out of the rounded squares"
- **Status:** active

A square-cornered header text bar placed over a `rounded=1` zone background sticks out
past the corner radius. Build each zone as ONE rounded swimlane instead:
`swimlane;rounded=1;startSize=28;fillColor=<border>;swimlaneFillColor=<tint>;pointerEvents=0;`
— the title band then follows the rounded outline. Playbook §2 updated accordingly.

Related: [[drawio-html-strips-angle-brackets]]
