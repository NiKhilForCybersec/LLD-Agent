#!/usr/bin/env python3
"""Leadership-visual generator — pluggable image-gen adapter.

Providers:
  openai  -> gpt-image-1 via POST /v1/images/generations   (env: OPENAI_API_KEY)
  google  -> gemini-2.5-flash-image via generateContent     (env: GEMINI_API_KEY)

Usage:
  python3 generate_visual.py --provider openai --prompt "..." --out visual.png
  python3 generate_visual.py --provider google --prompt-file prompt.txt --out visual.png

Stdlib only — no pip installs required.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

OPENAI_URL = "https://api.openai.com/v1/images/generations"
GOOGLE_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    "{model}:generateContent"
)
GOOGLE_DEFAULT_MODEL = "gemini-2.5-flash-image"


def _post_json(url, payload, headers):
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", **headers},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        sys.exit(f"ERROR {e.code} from {url.split('/')[2]}:\n{body}")
    except urllib.error.URLError as e:
        sys.exit(f"ERROR: cannot reach API: {e.reason}")


def _require_key(var):
    key = os.environ.get(var)
    if not key:
        sys.exit(
            f"ERROR: {var} is not set.\n"
            f"  export {var}=<your key>   # then re-run this command"
        )
    return key


def gen_openai(prompt, size, quality):
    key = _require_key("OPENAI_API_KEY")
    payload = {
        "model": "gpt-image-1",
        "prompt": prompt,
        "size": size,            # 1024x1024 | 1536x1024 | 1024x1536 | auto
        "quality": quality,      # low | medium | high | auto
        "n": 1,
    }
    data = _post_json(OPENAI_URL, payload, {"Authorization": f"Bearer {key}"})
    return base64.b64decode(data["data"][0]["b64_json"])


def gen_google(prompt, model):
    key = _require_key("GEMINI_API_KEY")
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }
    data = _post_json(
        GOOGLE_URL.format(model=model), payload, {"x-goog-api-key": key}
    )
    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                return base64.b64decode(inline["data"])
    sys.exit(
        "ERROR: Google response contained no image data. "
        "Raw response:\n" + json.dumps(data, indent=2)[:2000]
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--provider", choices=["openai", "google"], required=True)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--prompt", help="image prompt as a string")
    src.add_argument("--prompt-file", help="file containing the image prompt")
    ap.add_argument("--out", default="leadership-visual.png", help="output PNG path")
    ap.add_argument("--size", default="1536x1024",
                    help="openai only: 1024x1024 | 1536x1024 | 1024x1536 (default landscape)")
    ap.add_argument("--quality", default="high",
                    help="openai only: low | medium | high (default high)")
    ap.add_argument("--google-model", default=GOOGLE_DEFAULT_MODEL,
                    help=f"google only (default {GOOGLE_DEFAULT_MODEL})")
    args = ap.parse_args()

    prompt = args.prompt
    if args.prompt_file:
        with open(args.prompt_file, encoding="utf-8") as f:
            prompt = f.read().strip()
    if not prompt:
        sys.exit("ERROR: empty prompt")

    if args.provider == "openai":
        png = gen_openai(prompt, args.size, args.quality)
    else:
        png = gen_google(prompt, args.google_model)

    with open(args.out, "wb") as f:
        f.write(png)
    print(f"OK: wrote {args.out} ({len(png)} bytes) via {args.provider}")


if __name__ == "__main__":
    main()
