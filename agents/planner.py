"""Planner Agent."""

from typing import Dict, Any
from .base import BaseAgent


class PlannerAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are an AI planner for AML screening.

Available agents:

- web_search
- news_analyzer
- risk_scorer
- aggregator
- evaluator

Return JSON:

{
 "plan": [
  "web_search",
  "news_analyzer",
  "risk_scorer"
 ]
}
"""

    def create_plan(self, entity: str):

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Create AML screening plan for entity: {entity}"
        )

        response = chain.invoke({"entity": entity})

        result = self.safe_json_parse(response)

        result.setdefault("plan", [
            "web_search",
            "news_analyzer",
            "risk_scorer"
        ])

        return result