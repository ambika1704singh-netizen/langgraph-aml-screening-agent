from typing import Dict, Any
from .base import BaseAgent

class SupervisorAgent(BaseAgent):

    SYSTEM_PROMPT = """
You are the Supervisor Agent for an AML news screening system.

Your job:
1. Identify the entity name
2. Identify intent (news screening)
3. Check if request is valid

Return JSON:

{
 "entity": "",
 "intent": "",
 "allowed": true,
 "reason_if_blocked": null
}
"""

    def process(self, user_input: str) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Analyze this query: {input}"
        )

        response = chain.invoke({"input": user_input})

        return {
            "entity": user_input,
            "intent": "aml_news_screening",
            "allowed": True
        }