
import os
import json
from typing import Optional
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


class BaseAgent:
    """
    Base class for all AML agents.
    Provides:
    - LLM initialization
    - Prompt chain creation
    - Safe JSON parsing
    """

    def __init__(self, model_name: Optional[str] = None, temperature: float = 0.3):

        self.llm = ChatOpenAI(
            model_name=model_name or os.getenv("OPENAI_MODEL"),
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def create_chain(self, system_prompt: str, template: str):
        """
        Create a prompt + LLM runnable chain.
        Returns text output instead of AIMessage.
        """

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", template)
        ])

        # Convert model output to plain string
        return prompt | self.llm | StrOutputParser()

    def safe_json_parse(self, text: str):
        """
        Safely parse JSON output from the LLM.
        Returns empty dict if parsing fails.
        """

        try:
            return json.loads(text)
        except Exception:
            return {}
