"""Risk Scorer Agent."""

from typing import Dict, Any
from .base import BaseAgent


class RiskScorerAgent(BaseAgent):

    SYSTEM_PROMPT = """
Calculate AML risk score.

Rules:

Money laundering → 90
Fraud → 70
Sanctions → 95
Corruption → 80

Return JSON:

{
 "risk_score": 0,
 "risk_level": ""
}
"""

    def score(self, risks) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Score risks: {risks}"
        )

        response = chain.invoke({"risks": risks})

        result = self.safe_json_parse(response)

        result.setdefault("risk_score", 0)
        result.setdefault("risk_level", "LOW")

        return result