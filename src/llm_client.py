"""Small wrapper around the Groq chat-completions API."""
import json
import re
from groq import Groq
from .config import GROQ_API_KEY, MODEL_NAME


class LLMClient:
    def __init__(self, api_key: str | None = None, model: str = MODEL_NAME):
        key = api_key or GROQ_API_KEY
        if not key:
            raise ValueError("Set GROQ_API_KEY before starting the application.")
        self.client = Groq(api_key=key)
        self.model = model

    def ask_for_json(self, system_prompt: str, user_prompt: str) -> dict:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
            max_completion_tokens=1800,
            response_format={"type": "json_object"},
        )
        content = response.choices[0].message.content or "{}"
        try:
            result = json.loads(content)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", content, re.DOTALL)
            if not match:
                raise ValueError("The model response was not valid JSON.") from None
            result = json.loads(match.group(0))
        if not isinstance(result, dict):
            raise ValueError("The model response must be a JSON object.")
        return result
