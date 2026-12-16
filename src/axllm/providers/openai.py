import os

import openai

from axllm.providers.base import Provider


class OpenAIProvider(Provider):
    """OpenAI, or any server with the same API when ``base_url`` is set (Ollama, vLLM...)."""

    def __init__(
        self, model_id: str, base_url: str | None = None, api_key_env: str = "OPENAI_API_KEY", **_
    ):
        # Local servers ignore the key, but the client refuses to start without one.
        key = os.environ.get(api_key_env) or ("unused" if base_url else None)
        self.client = openai.OpenAI(base_url=base_url, api_key=key)
        self.model_id = model_id
        self.usage = {}

    def complete(self, system, user, temperature, seed):
        messages = [{"role": "system", "content": system}] if system else []
        messages.append({"role": "user", "content": user})
        options = {}
        if temperature is not None:
            options["temperature"] = temperature
        if seed is not None:
            options["seed"] = seed
        answer = self.client.chat.completions.create(
            model=self.model_id, messages=messages, **options
        )
        if answer.usage:
            self.usage = {
                "input_tokens": answer.usage.prompt_tokens,
                "output_tokens": answer.usage.completion_tokens,
            }
        return answer.choices[0].message.content or ""
