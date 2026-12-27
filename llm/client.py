"""Optional LLM client stub.
Replace the mock with a real provider (OpenAI, Anthropic, Grok, local, …).
"""
import os
from typing import Optional

class LLMClient:
    def __init__(self, provider: str = "mock"):
        self.provider = provider
        self.api_key = os.getenv("LLM_API_KEY")

    def complete(self, prompt: str, system: Optional[str] = None) -> str:
        if self.provider == "mock" or not self.api_key:
            # Deterministic mock for scaffold / offline use
            return (
                f"[MOCK LLM]\n"
                f"System: {system or 'none'}\n"
                f"Prompt excerpt: {prompt[:240]}…\n"
                f"→ Suggested continuation based on goal context."
            )
        # Real call would go here, e.g.:
        # return openai.ChatCompletion.create(...)
        raise NotImplementedError("Set LLM_API_KEY and implement provider")

llm = LLMClient()
