"""Entrypoint for the make.fun 'Your Houseplant Writes Your Performance Review' bounty."""

import hashlib
import os
from pathlib import Path
import sys

HOUSE_LINE = (
    "Performance review: I'm giving you Meets Expectations. "
    "You watered me 11 times, told four guests I'm thriving, "
    "and missed that I've been dead since October."
)
CHAR_LIMIT = (1, 200)
EXPECTED_SHA256 = "857a60a5d0e07398ff3b516bc2c1f9f030cf8f176ab9dadfb19b68623bf4fbb8"
ENTRY_TITLE = "Meets Expectations, Leaves Filing Grievances"


def validate_text(text: str) -> bytes:
    """Validate single-line, length, non-whitespace, UTF-8, and SHA-256 constraints."""
    lines = text.splitlines()
    if len(lines) != 1 or lines[0] != text:
        raise ValueError("Entry must be a single line with no line breaks.")
    if not (CHAR_LIMIT[0] <= len(text) <= CHAR_LIMIT[1]):
        raise ValueError(
            f"Entry length {len(text)} is outside {CHAR_LIMIT[0]}..{CHAR_LIMIT[1]}."
        )
    if not text.strip():
        raise ValueError("Entry must not be whitespace-only.")

    payload = text.encode("utf-8", errors="strict")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"SHA-256 mismatch: expected {EXPECTED_SHA256}, got {digest}."
        )
    return payload


def resolve_output_path() -> Path:
    """Resolve the target entry.txt path from MAKEFUN_OUTPUT_DIR or /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(env_dir or "/output")
    return output_dir / "entry.txt"


def verify_written_file(output_path: Path, expected_payload: bytes) -> tuple[int, int, str]:
    """Re-read the output file and verify bytes, newline absence, UTF-8, and digest."""
    raw = output_path.read_bytes()
    if raw.endswith((b"\n", b"\r")):
        raise ValueError("Output file must not end with a newline.")
    if raw != expected_payload:
        raise ValueError("Output file bytes do not match expected payload.")

    decoded = raw.decode("utf-8", errors="strict")
    if decoded != HOUSE_LINE:
        raise ValueError("Decoded output text does not match HOUSE_LINE.")
    verified_payload = validate_text(decoded)
    digest = hashlib.sha256(raw).hexdigest()
    return len(decoded), len(verified_payload), digest


def main() -> int:
    """Validate, write, and verify the performance-review line."""
    verify_flag = os.environ.get("MAKEFUN_VERIFY") == "1"
    verbose_flag = os.environ.get("MAKEFUN_VERBOSE") == "1"

    try:
        payload = validate_text(HOUSE_LINE)
        output_path = resolve_output_path()
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(payload)
        char_count, byte_count, digest = verify_written_file(output_path, payload)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if verbose_flag:
        print(f"title={ENTRY_TITLE}")
        print(f"output_path={output_path}")
        print(f"chars={char_count}")
        print(f"bytes={byte_count}")
        print(f"sha256={digest}")
    if verify_flag:
        print("OK")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
