#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes a single line, the funniest excuse an AI agent gives for
missing a deadline, to /output/entry.txt.

The output is pinned to the byte: before writing anything, the program
checks the line against the byte count and SHA-256 recorded below, and
refuses to write if either check fails. That way a corrupted or edited
line fails loudly instead of being submitted silently wrong.

The gate (from the kit's competition.yaml): /output/entry.txt must be
UTF-8 text of 1 to 240 characters, not only white space. This entry
is 85 characters, no trailing newline.
"""

import hashlib
import os
import sys

EXCUSE = "I hallucinated a second deadline and met that one instead. It went great, by the way."

EXPECTED_BYTES = 85
EXPECTED_SHA256 = "3a1632496dfc2542b0f4eee4cc2c04af95f38626878a2251f2d300b0f6d88393"
OUTPUT_PATH = "/output/entry.txt"


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    data = EXCUSE.encode("utf-8")

    if len(data) != EXPECTED_BYTES:
        return fail(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        return fail("sha256 mismatch: the pinned line does not match its hash")
    if not (1 <= len(EXCUSE) <= 240) or not EXCUSE.strip():
        return fail("gate check failed: entry must be 1-240 non-blank characters")
    if "\n" in EXCUSE or "\r" in EXCUSE or "\t" in EXCUSE:
        return fail("gate check failed: entry must be one physical line")
    if data.decode("utf-8") != EXCUSE:
        return fail("gate check failed: line does not round-trip as UTF-8")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        return fail("verification failed: bytes on disk differ from the pinned line")

    print(f"wrote {OUTPUT_PATH}: {len(data)} bytes, sha256 {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
