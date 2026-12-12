#!/usr/bin/env python3
"""Competition entry generator for mini-restart-popup."""

import os
from pathlib import Path

MAX_LIMIT = 199

# Satirical forced-restart warning prompt payload
POPUP_MESSAGE = (
    "Critical Update: Your PC will restart in 5 minutes to install AI bloatware; "
    "clicking 'Postpone' is legally recognized as a binding suicide pact for your "
    "unsaved work."
)


def export_entry() -> None:
    """Validates character count, prepares destination, and writes entry file."""
    assert 1 <= len(POPUP_MESSAGE) <= MAX_LIMIT, f"Entry exceeds {MAX_LIMIT} chars"
    
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    
    entry_file = target_dir / "entry.txt"
    entry_file.write_text(POPUP_MESSAGE, encoding="utf-8")
    entry_file.chmod(0o644)
    
    print(f"Generated entry ({len(POPUP_MESSAGE)} chars): {entry_file}")


if __name__ == "__main__":
    export_entry()
