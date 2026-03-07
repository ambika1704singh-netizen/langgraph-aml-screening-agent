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

# Convert API input -> Graph State

# -----------------------------

def format_input(data):


# Handle dict input (LangServe playground)
 if isinstance(data, dict):
    entity = data.get("user_input") or data.get("input") or data.get("entity")

# Handle Pydantic model input
 else:
    entity = data.user_input

 return {
    "entity": entity,
    "plan": [],
    "articles": [],
    "analysis": [],
    "risk_score": 0.0,
    "result": {},
}


# -----------------------------

# Runnable pipeline

# -----------------------------

chain = RunnableLambda(format_input) | aml_graph

# -----------------------------

# FastAPI App

# -----------------------------

app = FastAPI(
title="AML Negative News Screening Agent",
version="1.0",
description="Multi-agent AML negative news screening using LangGraph",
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

# Root Endpoint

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

# Run Locally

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

