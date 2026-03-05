"""Web Search Agent."""

from typing import Dict, Any
from .base import BaseAgent


class WebSearchAgent(BaseAgent):

    SYSTEM_PROMPT = """
You search for negative news related to an entity.

Return JSON:

{
 "articles": [
  {
   "title": "",
   "source": "",
   "summary": ""
  }
 ]
}
"""

    def search(self, entity: str) -> Dict[str, Any]:

        chain = self.create_chain(
            self.SYSTEM_PROMPT,
            "Find negative news for entity: {entity}"
        )

        response = chain.invoke({"entity": entity})

        result = self.safe_json_parse(response)

        result.setdefault("articles", [])

        return result