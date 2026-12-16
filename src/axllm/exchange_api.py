"""The small API shown to models in the disguised condition (P4).

It must not mention the prisoner's dilemma: models import it as ``exchange``.
"""

SHARE = "SHARE"
KEEP = "KEEP"


class Trader:
    """Base class. ``self.rng.random()`` returns a float in [0, 1)."""

    rng = None

    def decide(self, my_moves, their_moves):
        raise NotImplementedError
