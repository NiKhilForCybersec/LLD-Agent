#!/usr/bin/env python3
"""
Write siem-shapes-template.drawio with all icons embedded as base64 SVG data URIs.
No network required — broken CDN icons replaced with hand-crafted brand SVGs.
"""
import base64, os, re
import xml.etree.ElementTree as ET

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "siem-shapes-template.drawio")

# ── Hand-crafted SVGs (brand colors + recognizable shape/text) ────────────────
SVGS = {
    # slug used in the CDN URL → SVG string
    "crowdstrike": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#00033C"/>'
        # Stylised falcon head
        '<polygon points="50,10 68,28 60,28 60,50 40,50 40,28 32,28" fill="#E01B22"/>'
        '<rect x="28" y="58" width="44" height="8" rx="3" fill="#E01B22"/>'
        '<text x="50" y="85" font-family="Arial,sans-serif" font-size="11" '
        'font-weight="bold" fill="white" text-anchor="middle">CrowdStrike</text>'
        '</svg>'
    ),
    "servicenow": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<circle cx="50" cy="50" r="48" fill="#62D84E"/>'
        '<text x="50" y="43" font-family="Arial,sans-serif" font-size="15" '
        'font-weight="bold" fill="white" text-anchor="middle">Service</text>'
        '<text x="50" y="64" font-family="Arial,sans-serif" font-size="15" '
        'font-weight="bold" fill="white" text-anchor="middle">Now</text>'
        '</svg>'
    ),
    "zscaler": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#009BDE"/>'
        '<text x="50" y="72" font-family="Arial,sans-serif" font-size="68" '
        'font-weight="bold" fill="white" text-anchor="middle">Z</text>'
        '</svg>'
    ),
    "proofpoint": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#FF5A00"/>'
        # Three horizontal lines (abstracted document/email filter icon)
        '<rect x="18" y="28" width="64" height="11" rx="4" fill="white"/>'
        '<rect x="18" y="45" width="44" height="11" rx="4" fill="white"/>'
        '<rect x="18" y="62" width="54" height="11" rx="4" fill="white"/>'
        '</svg>'
    ),
    "checkpoint": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#CC0000"/>'
        '<path d="M22 52 L42 72 L78 30" stroke="white" stroke-width="12" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "mandiant": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" fill="#E31F26"/>'
        '<text x="50" y="73" font-family="Arial,sans-serif" font-size="72" '
        'font-weight="bold" fill="white" text-anchor="middle">M</text>'
        '</svg>'
    ),
    "microsoftdefender": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#00A4EF"/>'
        '<stop offset="100%" stop-color="#0063B1"/>'
        '</linearGradient></defs>'
        '<path d="M50 5 L88 20 L88 52 Q88 78 50 95 Q12 78 12 52 L12 20 Z" fill="url(#g)"/>'
        '<path d="M34 50 L46 64 L68 36" stroke="white" stroke-width="9" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "microsoftentra": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<defs><linearGradient id="eg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#0078D4"/>'
        '<stop offset="100%" stop-color="#6264A7"/>'
        '</linearGradient></defs>'
        '<rect width="100" height="100" rx="14" fill="url(#eg)"/>'
        # Person silhouette (identity icon)
        '<circle cx="50" cy="35" r="15" fill="white" opacity="0.9"/>'
        '<path d="M18 82 Q18 58 50 58 Q82 58 82 82 Z" fill="white" opacity="0.9"/>'
        '</svg>'
    ),
    # Confirmed working on CDN — embed anyway for offline use
    "paloaltonetworks": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="8" fill="#FA582D"/>'
        '<text x="50" y="46" font-family="Arial,sans-serif" font-size="13" '
        'font-weight="bold" fill="white" text-anchor="middle">Palo Alto</text>'
        '<text x="50" y="66" font-family="Arial,sans-serif" font-size="13" '
        'font-weight="bold" fill="white" text-anchor="middle">Networks</text>'
        '</svg>'
    ),
    "okta": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="8" fill="#007DC1"/>'
        '<circle cx="50" cy="50" r="26" fill="none" stroke="white" stroke-width="10"/>'
        '</svg>'
    ),
    "googlechronicle": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<circle cx="50" cy="50" r="48" fill="#4285F4"/>'
        '<text x="50" y="42" font-family="Arial,sans-serif" font-size="14" '
        'font-weight="bold" fill="white" text-anchor="middle">Google</text>'
        '<text x="50" y="62" font-family="Arial,sans-serif" font-size="13" '
        'font-weight="bold" fill="white" text-anchor="middle">SecOps</text>'
        '</svg>'
    ),
}


def to_uri(svg_str):
    raw = svg_str.encode("utf-8")
    b64 = base64.b64encode(raw).decode()
    return "data:image/svg+xml;base64," + b64


def main():
    cache = {slug: to_uri(svg) for slug, svg in SVGS.items()}

    ET.register_namespace("", "")
    tree = ET.parse(TEMPLATE)
    root_el = tree.getroot()

    patched = 0
    for cell in root_el.iter("mxCell"):
        style = cell.get("style", "")
        if "cdn.simpleicons.org" not in style:
            continue
        m = re.search(r"cdn\.simpleicons\.org/([A-Za-z0-9_-]+)", style)
        if not m:
            continue
        slug = m.group(1)
        if slug not in cache:
            print(f"  SKIP {slug} (no SVG defined for this slug)")
            continue
        new_style = re.sub(
            r"image=https://cdn\.simpleicons\.org/[^;\"]+",
            "image=" + cache[slug],
            style,
        )
        cell.set("style", new_style)
        patched += 1
        label = cell.get("value", "?")[:35]
        print(f"  embedded {slug:25s}  ({label})")

    tree.write(TEMPLATE, encoding="unicode", xml_declaration=True)
    print(f"\nDone — {patched} icons embedded offline in {TEMPLATE}")
    print("Close and re-open the file in draw.io to see the fixed icons.")


if __name__ == "__main__":
    main()
