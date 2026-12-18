#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
the auto-reply a cat sets up while its owner is on vacation.

The joke: the cat treats the owner's absence not as a gap to cover
but as a promotion. Corporate triage language ("read your email")
collides with feline process — silent judgment, then physically
sitting on the problem until its urgency subsides, which is exactly
how a cat handles anything it considers beneath a direct response.
"""

import os
from pathlib import Path

REPLY = (
    "The human is on vacation until Monday. I have promoted myself to "
    "management, read your email, judged it in silence, and am now "
    "sitting on it until it feels less urgent."
)


def main() -> None:
    assert REPLY.strip(), "reply must not be blank"
    assert "\n" not in REPLY, "reply must be a single line"
    assert 1 <= len(REPLY) <= 200, f"reply must be 1-200 chars, got {len(REPLY)}"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(REPLY, encoding="utf-8")

    written = out_file.read_text(encoding="utf-8")
    assert written == REPLY, "round-trip mismatch"
    print(f"Wrote {len(REPLY)} chars to {out_file}")


if __name__ == "__main__":
    main()
