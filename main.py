"""Copy this repository's cat review into the runner's output directory."""

from pathlib import Path
import os

def write_entry(line_path: Path, output_dir: Path) -> None:
    """Write the source text unchanged and make the resulting file world-readable."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    # Keep the UTF-8 content, including its final newline, exactly as stored.
    entry.write_text(line_path.read_text(encoding="utf-8"), encoding="utf-8")
    entry.chmod(0o644)


# Anchor input to this script; the runner can override the output location.
line_path = Path(__file__).resolve().parent / "line.txt"
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
write_entry(line_path, output_dir)
