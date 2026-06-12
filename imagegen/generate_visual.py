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
import re
import sys
import urllib.error
import urllib.request

OPENAI_URL = "https://api.openai.com/v1/images/generations"
OPENAI_EDIT_URL = "https://api.openai.com/v1/images/edits"
OPENAI_MODELS_URL = "https://api.openai.com/v1/models"


def resolve_openai_model(key, requested):
    """'auto' -> newest gpt-image-N[.M] base alias the key can use (skips -mini
    and dated snapshots). Falls back to gpt-image-1 if listing fails."""
    if requested != "auto":
        return requested
    try:
        req = urllib.request.Request(OPENAI_MODELS_URL,
                                     headers={"Authorization": f"Bearer {key}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            ids = [m["id"] for m in json.loads(r.read())["data"]]
        cands = []
        for mid in ids:
            m = re.fullmatch(r"gpt-image-(\d+(?:\.\d+)?)", mid)
            if m:
                cands.append((float(m.group(1)), mid))
        if cands:
            best = max(cands)[1]
            print(f"model: {best} (auto-selected newest available)")
            return best
    except Exception as exc:
        print(f"model list failed ({exc}); using gpt-image-1", file=sys.stderr)
    return "gpt-image-1"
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


def gen_openai(prompt, size, quality, model="auto"):
    key = _require_key("OPENAI_API_KEY")
    payload = {
        "model": resolve_openai_model(key, model),
        "prompt": prompt,
        "size": size,            # 1024x1024 | 1536x1024 | 1024x1536 | auto
        "quality": quality,      # low | medium | high | auto
        "n": 1,
    }
    data = _post_json(OPENAI_URL, payload, {"Authorization": f"Bearer {key}"})
    return base64.b64decode(data["data"][0]["b64_json"])


def gen_openai_edit(prompt, ref_image, size, quality, fidelity, model="auto"):
    """Restyle an existing diagram render (preserves topology/labels far better
    than text-to-image). Uses /v1/images/edits with input_fidelity."""
    key = _require_key("OPENAI_API_KEY")
    model = resolve_openai_model(key, model)
    with open(ref_image, "rb") as f:
        img = f.read()
    boundary = "----lldagentboundary7MA4YWxkTrZu0gW"
    def field(name, value):
        return (f"--{boundary}\r\nContent-Disposition: form-data; "
                f'name="{name}"\r\n\r\n{value}\r\n').encode()
    parts = [
        field("model", model),
        field("prompt", prompt),
        field("size", size),
        field("quality", quality),
        field("n", "1"),
    ]
    # input_fidelity is a gpt-image-1-family parameter; newer models reject it
    if model.startswith("gpt-image-1"):
        parts.append(field("input_fidelity", fidelity))
    body = b"".join(parts + [
        (f"--{boundary}\r\nContent-Disposition: form-data; "
         f'name="image"; filename="ref.png"\r\n'
         f"Content-Type: image/png\r\n\r\n").encode(),
        img, b"\r\n",
        f"--{boundary}--\r\n".encode(),
    ])
    req = urllib.request.Request(
        OPENAI_EDIT_URL, data=body, method="POST",
        headers={"Authorization": f"Bearer {key}",
                 "Content-Type": f"multipart/form-data; boundary={boundary}"})
    try:
        with urllib.request.urlopen(req, timeout=600) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"ERROR {e.code} from api.openai.com:\n{e.read().decode('utf-8','replace')}")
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
    ap.add_argument("--openai-model", default="auto",
                    help="openai only: image model id, or 'auto' = newest gpt-image-N available (default)")
    ap.add_argument("--ref-image",
                    help="openai only: restyle this PNG (images/edits endpoint) — "
                         "preserves the real diagram's topology and labels")
    ap.add_argument("--fidelity", default="high", choices=["low", "high"],
                    help="openai --ref-image only: input_fidelity (default high)")
    args = ap.parse_args()

    prompt = args.prompt
    if args.prompt_file:
        with open(args.prompt_file, encoding="utf-8") as f:
            prompt = f.read().strip()
    if not prompt:
        sys.exit("ERROR: empty prompt")

    if args.provider == "openai":
        if args.ref_image:
            png = gen_openai_edit(prompt, args.ref_image, args.size,
                                  args.quality, args.fidelity, args.openai_model)
        else:
            png = gen_openai(prompt, args.size, args.quality, args.openai_model)
    else:
        if args.ref_image:
            sys.exit("ERROR: --ref-image is currently openai-only")
        png = gen_google(prompt, args.google_model)

    with open(args.out, "wb") as f:
        f.write(png)
    print(f"OK: wrote {args.out} ({len(png)} bytes) via {args.provider}")


if __name__ == "__main__":
    main()
