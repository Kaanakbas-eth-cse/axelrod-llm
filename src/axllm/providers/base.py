from abc import ABC, abstractmethod


class ProviderRefusal(RuntimeError):
    """The model declined to answer. Recorded as a rejection, never retried elsewhere."""


class Provider(ABC):
    """One model. ``usage`` holds the token counts of the last call."""

    usage: dict[str, int]

    @abstractmethod
    def complete(self, system: str, user: str, temperature: float | None, seed: int | None) -> str:
        """Return the full text answer. ``temperature=None`` means: do not send it."""
