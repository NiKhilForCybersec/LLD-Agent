#!/usr/bin/env python3
"""Fetch SVGs from simple-icons CDN and return base64 data URIs for draw.io."""
import base64
import urllib.request
import sys

ICONS = {
    "microsoftentra":    "https://cdn.simpleicons.org/microsoftentra",
    "microsoftdefender": "https://cdn.simpleicons.org/microsoftdefender",
    "paloaltonetworks":  "https://cdn.simpleicons.org/paloaltonetworks",
    "checkpoint":        "https://cdn.simpleicons.org/checkpoint",
    "okta":              "https://cdn.simpleicons.org/okta",
    "proofpoint":        "https://cdn.simpleicons.org/proofpoint",
    "zscaler":           "https://cdn.simpleicons.org/zscaler",
    "crowdstrike":       "https://cdn.simpleicons.org/crowdstrike",
    "mandiant":          "https://cdn.simpleicons.org/mandiant",
    "servicenow":        "https://cdn.simpleicons.org/servicenow",
    "googlechronicle":   "https://cdn.simpleicons.org/googlechronicle",
}

results = {}
for name, url in ICONS.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=10).read()
        # Fix 1em intrinsic size so draw.io scales correctly
        data = data.replace(b'width="1em"', b'width="24"').replace(b'height="1em"', b'height="24"')
        b64 = base64.b64encode(data).decode()
        results[name] = "data:image/svg+xml;base64," + b64
        print(f"OK   {name} ({len(data)} bytes)")
    except Exception as e:
        results[name] = None
        print(f"FAIL {name}: {e}")

print("\n--- RESULTS ---")
for name, uri in results.items():
    if uri:
        print(f"{name}: {uri[:80]}...")
    else:
        print(f"{name}: FAILED")
