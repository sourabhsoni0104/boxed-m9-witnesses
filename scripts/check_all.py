"""Run every research verifier and report any failures."""

from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parents[1]
    failed = False
    count = 0
    for folder in ("drafts", "results"):
        for script in sorted((root / folder).rglob("verify.py")):
            if not script.is_file():
                continue
            count += 1
            name = script.relative_to(root)
            print(f"Running {name}", flush=True)
            result = subprocess.run([sys.executable, script.name], cwd=script.parent)
            if result.returncode:
                print(f"FAILED {name} (exit {result.returncode})", file=sys.stderr)
                failed = True

    print(f"Ran {count} verifier(s).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
