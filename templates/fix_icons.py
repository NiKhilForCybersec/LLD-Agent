#!/usr/bin/env python3
"""
Replace cdn.simpleicons.org URLs in siem-shapes-template.drawio with
embedded SVG data URIs so all icons render offline.

Sources tried in order:
  1. cdn.simpleicons.org/{slug}
  2. cdn.jsdelivr.net/npm/simple-icons/icons/{slug}.svg
  3. Hand-crafted fallback SVG (brand colors + recognisable shape)
"""
import base64, os, re, sys, urllib.request
import xml.etree.ElementTree as ET

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "siem-shapes-template.drawio")

# ── hand-crafted fallback SVGs (brand colors + text/shape) ────────────────────
_SVG = {
    "crowdstrike": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#00033C"/>'
        '<polygon points="50,12 70,32 58,32 58,55 42,55 42,32 30,32" fill="#E01B22"/>'
        '<rect x="28" y="62" width="44" height="8" rx="3" fill="#E01B22"/>'
        '<text x="50" y="88" font-family="Arial,sans-serif" font-size="12" '
        'font-weight="bold" fill="white" text-anchor="middle">CrowdStrike</text>'
        '</svg>'
    ),
    "servicenow": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<circle cx="50" cy="50" r="48" fill="#62D84E"/>'
        '<text x="50" y="44" font-family="Arial,sans-serif" font-size="14" '
        'font-weight="bold" fill="white" text-anchor="middle">Service</text>'
        '<text x="50" y="63" font-family="Arial,sans-serif" font-size="14" '
        'font-weight="bold" fill="white" text-anchor="middle">Now</text>'
        '</svg>'
    ),
    "zscaler": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#009BDE"/>'
        '<text x="50" y="68" font-family="Arial,sans-serif" font-size="60" '
        'font-weight="bold" fill="white" text-anchor="middle">Z</text>'
        '</svg>'
    ),
    "proofpoint": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#FF6600"/>'
        '<rect x="18" y="30" width="64" height="10" rx="4" fill="white"/>'
        '<rect x="18" y="46" width="44" height="10" rx="4" fill="white"/>'
        '<rect x="18" y="62" width="64" height="10" rx="4" fill="white"/>'
        '</svg>'
    ),
    "checkpoint": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#CC0000"/>'
        '<path d="M25 50 L45 70 L78 30" stroke="white" stroke-width="12" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "mandiant": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" fill="#E31F26"/>'
        '<text x="50" y="70" font-family="Arial,sans-serif" font-size="70" '
        'font-weight="bold" fill="white" text-anchor="middle">M</text>'
        '</svg>'
    ),
    "microsoftdefender": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<path d="M50 5 L88 20 L88 52 Q88 78 50 95 Q12 78 12 52 L12 20 Z" fill="#00A4EF"/>'
        '<path d="M34 50 L46 64 L68 36" stroke="white" stroke-width="9" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "microsoftentra": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<rect width="100" height="100" rx="14" fill="#0078D4"/>'
        '<circle cx="50" cy="36" r="16" fill="white" opacity="0.9"/>'
        '<path d="M18 82 Q18 60 50 60 Q82 60 82 82 Z" fill="white" opacity="0.9"/>'
        '</svg>'
    ),
    "googlechronicle": (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="24" height="24">'
        '<circle cx="50" cy="50" r="48" fill="#4285F4"/>'
        '<text x="50" y="44" font-family="Arial,sans-serif" font-size="13" '
        'font-weight="bold" fill="white" text-anchor="middle">Google</text>'
        '<text x="50" y="62" font-family="Arial,sans-serif" font-size="13" '
        'font-weight="bold" fill="white" text-anchor="middle">SecOps</text>'
        '</svg>'
    ),
    "paloaltonetworks": None,   # keep CDN — confirmed working
    "okta":             None,   # keep CDN — confirmed working
}

CDN_URLS = [
    "https://cdn.simpleicons.org/{slug}",
    "https://cdn.jsdelivr.net/npm/simple-icons@latest/icons/{slug}.svg",
]


def fetch_svg(slug):
    for tmpl in CDN_URLS:
        url = tmpl.format(slug=slug)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            raw = urllib.request.urlopen(req, timeout=10).read()
            if b"<html" in raw[:100] or b"<!DOCTYPE" in raw[:100]:
                continue   # got an error page
            raw = raw.replace(b'width="1em"', b'width="24"').replace(b'height="1em"', b'height="24"')
            return raw, url
        except Exception:
            pass
    return None, None


def to_uri(svg_bytes):
    return "data:image/svg+xml;base64," + base64.b64encode(svg_bytes).decode()


def main():
    print("Building icon cache...")
    cache = {}   # slug -> data URI (or None = leave CDN URL as-is)

    for slug, fallback_svg in _SVG.items():
        if fallback_svg is None:
            # Confirmed-working CDN URL; leave in place, just try to embed anyway
            raw, src = fetch_svg(slug)
            if raw:
                cache[slug] = to_uri(raw)
                print(f"  OK   {slug} (embedded from {src})")
            else:
                cache[slug] = None   # leave CDN URL in place
                print(f"  KEEP {slug} (CDN URL kept)")
            continue

        # Try CDN first, fall back to hand-crafted SVG
        raw, src = fetch_svg(slug)
        if raw:
            cache[slug] = to_uri(raw)
            print(f"  OK   {slug} (embedded from {src})")
        else:
            raw = fallback_svg.encode()
            cache[slug] = to_uri(raw)
            print(f"  FALL {slug} (using hand-crafted fallback SVG)")

    # ── Parse and patch the diagram ──────────────────────────────────────────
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
        if slug not in cache or cache[slug] is None:
            print(f"  SKIP cell {cell.get('id')} ({slug}) — leaving CDN URL")
            continue
        new_style = re.sub(
            r"image=https://cdn\.simpleicons\.org/[^;\"]+",
            "image=" + cache[slug],
            style,
        )
        cell.set("style", new_style)
        patched += 1
        print(f"  patch cell id={cell.get('id')} label={cell.get('value','?')[:30]}")

    tree.write(TEMPLATE, encoding="unicode", xml_declaration=True)
    print(f"\nDone — {patched} cells patched → {TEMPLATE}")


if __name__ == "__main__":
    main()
