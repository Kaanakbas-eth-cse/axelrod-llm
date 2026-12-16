import anthropic

from axllm.providers.base import Provider, ProviderRefusal


class AnthropicProvider(Provider):
    def __init__(self, model_id: str, effort: str | None = None, max_tokens: int = 16000, **_):
        self.client = anthropic.Anthropic()
        self.model_id, self.effort, self.max_tokens = model_id, effort, max_tokens
        self.usage = {}

    def complete(self, system, user, temperature, seed):
        """The API has no seed parameter, so ``seed`` is ignored.

        No fallback model is configured on purpose: an answer from another model would be
        filed under the wrong name.
        """
        options = {}
        if system:
            options["system"] = system
        if temperature is not None:  # recent models reject this parameter
            options["temperature"] = temperature
        if self.effort:
            options["output_config"] = {"effort": self.effort}
        with self.client.messages.stream(
            model=self.model_id,
            max_tokens=self.max_tokens,
            messages=[{"role": "user", "content": user}],
            **options,
        ) as stream:
            message = stream.get_final_message()
        self.usage = {
            "input_tokens": message.usage.input_tokens,
            "output_tokens": message.usage.output_tokens,
        }
        if message.stop_reason == "refusal":
            raise ProviderRefusal("refusal")
        return "".join(block.text for block in message.content if block.type == "text")
