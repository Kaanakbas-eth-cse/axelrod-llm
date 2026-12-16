"""Seeds derived from names, so that results do not depend on execution order."""

import hashlib


def derive_seed(*parts: object) -> int:
    """Map any sequence of labels to a 32-bit seed, identically on every platform."""
    digest = hashlib.sha256("|".join(map(str, parts)).encode()).digest()
    return int.from_bytes(digest[:4], "big")
