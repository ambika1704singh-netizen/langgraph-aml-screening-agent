"""Guardrail Agent - Legal filter."""

from typing import Dict, Any
from .base import BaseAgent


class GuardrailAgent(BaseAgent):

    SYSTEM_PROMPT = """
You enforce AML compliance guardrails.

Block requests that:
- Target private individuals
- Ask for harassment
- Request illegal data

Return JSON:

{
 "allowed": true,
 "reason": ""
}
"""

    def check(self, entity: str) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Check if entity screening is allowed: {entity}"
        )

        response = chain.invoke({"entity": entity})

        result = self.safe_json_parse(response)

        result.setdefault("allowed", True)
        result.setdefault("reason", "")

        return result