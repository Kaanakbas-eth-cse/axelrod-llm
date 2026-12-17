"""The stored strategies must be exactly what the models wrote."""

import hashlib
import json
from pathlib import Path


def test_stored_code_matches_its_hash():
    for path in Path("strategies/llm").glob("*/*/*/meta.json"):
        recorded = json.loads(path.read_text(encoding="utf-8"))["sha256"]
        code = path.parent / "strategy.py"
        if recorded:
            assert hashlib.sha256(code.read_bytes()).hexdigest() == recorded, path.parent
