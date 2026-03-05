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

from graph import aml_graph


# Input schema for the API
class AMLInput(BaseModel):
    user_input: str = Field(
        description="Entity name or company to screen for AML negative news"
    )


# Create FastAPI app
app = FastAPI(
    title="AML Negative News Screening Agent",
    version="1.0",
    description="Multi-agent system for AML negative news screening using LangGraph",
)


# Enable CORS (important for web apps)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Root endpoint
@app.get("/")
def root():
    return {
        "status": "ok",
        "service": "AML Negative News Screening Agent",
        "docs": "/docs",
        "playground": "/aml/playground/",
    }


# Add LangServe route
add_routes(
    app,
    aml_graph.with_types(input_type=AMLInput),
    path="/aml",
)


# Local run (useful for development)
if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", 8000))

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port
    )