#!/usr/bin/env python3
"""Sync upstream SirilLM/siri-llm Siri.LLM.lpx and patch metadata for iOS/iPadOS/macOS."""

from pathlib import Path
import re
import sys
import urllib.request

UPSTREAM_URL = "https://raw.githubusercontent.com/SirilLM/siri-llm/main/Siri.LLM.lpx"
TARGET_PATH = Path(__file__).resolve().parent.parent / "Siri.LLM.lpx"


def fetch_upstream() -> str:
    req = urllib.request.Request(UPSTREAM_URL, headers={"User-Agent": "loon-plugins-sync/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        if resp.status != 200:
            raise RuntimeError(f"Unexpected HTTP status: {resp.status}")
        return resp.read().decode("utf-8")


def patch_lpx(raw: str) -> str:
    # Basic integrity check so a broken upstream response never overwrites the plugin
    for marker in ("[Argument]", "[Script]", "[MitM]", "prod-yabuli.qianwen.com"):
        if marker not in raw:
            raise RuntimeError(f"Upstream LPX missing required section/marker: {marker}")

    lines = raw.replace("\r\n", "\n").split("\n")
    out = []
    has_system = False

    for line in lines:
        if re.match(r"^#!system\s*=", line, flags=re.IGNORECASE):
            out.append("#!system=iOS, iPadOS, macOS")
            has_system = True
            continue
        if re.match(r"^#!loon_version\s*=", line, flags=re.IGNORECASE):
            # Loon macOS uses 0.x versioning while iOS uses 3.x; omit version gate for cross-platform use
            continue
        out.append(line)

    if not has_system:
        insert_idx = 0
        for i, line in enumerate(out):
            if line.startswith("#!"):
                insert_idx = i + 1
            elif line.strip() == "":
                break
        out.insert(insert_idx, "#!system=iOS, iPadOS, macOS")

    return "\n".join(out).rstrip("\n") + "\n"


def main() -> int:
    raw = fetch_upstream()
    patched = patch_lpx(raw)
    old = TARGET_PATH.read_text(encoding="utf-8") if TARGET_PATH.exists() else ""
    if patched == old:
        print("No changes detected.")
        return 0
    TARGET_PATH.write_text(patched, encoding="utf-8")
    print(f"Updated {TARGET_PATH} ({len(patched)} chars).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
