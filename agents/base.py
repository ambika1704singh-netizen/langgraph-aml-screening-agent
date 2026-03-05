import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

class BaseAgent:

    def __init__(self, model_name: Optional[str] = None, temperature: float = 0.3):

        self.llm = ChatOpenAI(
            model_name=model_name or os.getenv("OPENAI_MODEL"),
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def create_chain(self, system_prompt: str, template: str):

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", template)
        ])

        return prompt | self.llm