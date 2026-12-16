from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160
EXPECTED_CHARS = 138
ENTRY = (
    "3:17. Mia took the car keys off my magnet again. "
    "I hummed louder so you wouldn't hear the stairs. "
    "If she dents it, I was never plugged in."
)


def main() -> None:
    expected_bytes = ENTRY.encode("utf-8")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(expected_bytes)

    written_bytes = OUTPUT_PATH.read_bytes()
    if written_bytes != expected_bytes:
        raise ValueError(
            f"Byte mismatch: wrote {len(written_bytes)} bytes, expected {len(expected_bytes)} bytes"
        )

    decoded = written_bytes.decode("utf-8")
    if written_bytes.endswith((b"\n", b"\r")):
        raise ValueError("Entry must not have a trailing newline")

    if "\n" in decoded or "\r" in decoded or len(decoded.splitlines()) != 1:
        raise ValueError("Entry must be a single line")

    if len(decoded) != EXPECTED_CHARS:
        raise ValueError(
            f"Entry must be exactly {EXPECTED_CHARS} characters: got {len(decoded)}"
        )

    if len(decoded) > MAX_CHARS:
        raise ValueError(
            f"Entry exceeds {MAX_CHARS}-character cap: {len(decoded)} characters"
        )


if __name__ == "__main__":
    main()
