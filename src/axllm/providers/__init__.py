"""Language model providers behind one interface."""

from axllm.providers.base import Provider, ProviderRefusal

__all__ = ["Provider", "ProviderRefusal", "make_provider"]


def make_provider(provider: str, model_id: str, **options: object) -> Provider:
    """Import SDKs lazily, so that the rest of the code runs without them."""
    if provider == "mock":
        from axllm.providers.mock import MockProvider

        return MockProvider()
    if provider == "anthropic":
        from axllm.providers.anthropic import AnthropicProvider

        return AnthropicProvider(model_id, **options)
    if provider == "openai":
        from axllm.providers.openai import OpenAIProvider

        return OpenAIProvider(model_id, **options)
    raise ValueError(f"unknown provider: {provider}")
