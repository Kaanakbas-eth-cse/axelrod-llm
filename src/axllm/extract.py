"""Pull the Python code out of a model's answer."""

import re

_FENCE = re.compile(r"```[ \t]*(?:python|py)?[ \t]*\r?\n(.*?)```", re.DOTALL | re.IGNORECASE)


class ExtractionError(ValueError):
    """The answer does not contain exactly one code block."""


def extract_code(response: str) -> str:
    """Return the single fenced block. The prompt asks for one, so two is an error."""
    blocks = [b.strip() for b in _FENCE.findall(response) if b.strip()]
    if not blocks:
        raise ExtractionError("no_code_block")
    if len(blocks) > 1:
        raise ExtractionError("several_code_blocks")
    return blocks[0] + "\n"
