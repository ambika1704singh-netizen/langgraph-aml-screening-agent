"""News Analyzer Agent."""

from typing import Dict, Any
from .base import BaseAgent


class NewsAnalyzerAgent(BaseAgent):

    SYSTEM_PROMPT = """
Analyze articles for AML risks.

Detect:

- money laundering
- fraud
- corruption
- sanctions
- financial crime

Return JSON:

{
 "risk_events": []
}
"""

    def analyze(self, articles) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Analyze articles: {articles}"
        )

        response = chain.invoke({"articles": articles})

        result = self.safe_json_parse(response)

        result.setdefault("risk_events", [])

        return result