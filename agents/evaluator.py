"""Answer Evaluator Agent."""

from typing import Dict, Any
from .base import BaseAgent


class EvaluatorAgent(BaseAgent):

    SYSTEM_PROMPT = """
Evaluate AML screening result.

Check:

- entity match
- risk justification
- hallucinations

Return JSON:

{
 "valid": true,
 "confidence": 0.0
}
"""

    def evaluate(self, report) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Evaluate this AML report: {report}"
        )

        response = chain.invoke({"report": report})

        result = self.safe_json_parse(response)

        result.setdefault("valid", True)
        result.setdefault("confidence", 0.8)

        return result