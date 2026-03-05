"""
LangServe server for AML Negative News Screening Agent
"""

import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langserve import add_routes
from pydantic import BaseModel, Field

from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableLambda

from graph import aml_graph


# -----------------------------
# Input Schema
# -----------------------------
class AMLInput(BaseModel):
    user_input: str = Field(
        description="Entity name or company to screen for AML negative news"
    )


# -----------------------------
# Convert API input -> LangGraph messages
# -----------------------------
def format_input(data: AMLInput):
    return {
        "messages": [
            HumanMessage(content=data.user_input)
        ]
    }


# Chain: Input formatter -> LangGraph
chain = RunnableLambda(format_input) | aml_graph


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(
    title="AML Negative News Screening Agent",
    version="1.0",
    description="Multi-agent system for AML negative news screening using LangGraph",
)


# -----------------------------
# Enable CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Root endpoint
# -----------------------------
@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "AML Negative News Screening Agent",
        "docs": "/docs",
        "playground": "/aml/playground/",
    }


# -----------------------------
# LangServe Routes
# -----------------------------
add_routes(
    app,
    chain.with_types(input_type=AMLInput),
    path="/aml",
)


# -----------------------------
# Local run
# -----------------------------
if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 8000))

    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=port,
        reload=True,
    )
