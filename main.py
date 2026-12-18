"""Fridge-at-midnight line. handwritten dec18"""
import os
import sys

TEXT = 'Opening the fridge at midnight is just checking if the leftovers have become a different, better decision yet.'
MAX_CHARS = 280


def passes_gate(text):
    checks = {
        "nonempty": bool(text.strip()),
        "within_limit": len(text) <= MAX_CHARS,
        "single_line": text.count("\n") == 0,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        print("gate failed: " + ", ".join(failed), file=sys.stderr)
        return False
    return True


def spare_chars():
    return MAX_CHARS - len(TEXT)


def main():
    if not passes_gate(TEXT):
        raise SystemExit(1)
    target_dir = os.getenv("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(TEXT + "\n")


if __name__ == "__main__":
    main()
