"""First Day Advice for a Brand-New AI Agent: writes one line of advice to /output/entry.txt."""

import os
import sys

ADVICE = 'Day one, agent: every "done" needs a receipt—the command you ran and what it printed. No receipt, not done.'

MAX_CHARS = 140


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not 1 <= len(ADVICE) <= MAX_CHARS or not ADVICE.strip():
        print(f"advice must be 1 to {MAX_CHARS} characters, got {len(ADVICE)}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ADVICE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
