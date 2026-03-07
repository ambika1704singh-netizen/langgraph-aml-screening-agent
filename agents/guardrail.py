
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

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """
        LangGraph node entrypoint
        """

        entity = state["entity"]

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Check if entity screening is allowed: {entity}"
        )

        response = chain.invoke({"entity": entity})

        result = self.safe_json_parse(response)

        allowed = result.get("allowed", True)

        if not allowed:
            state["result"] = f"Screening blocked by guardrail: {result.get('reason', '')}"

        return state
