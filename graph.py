from langgraph.graph import StateGraph, END
from typing import TypedDict

# import all agents

from agents.supervisor import SupervisorAgent
from agents.guardrail import GuardrailAgent
from agents.planner import PlannerAgent
from agents.web_search import WebSearchAgent
from agents.news_analyzer import NewsAnalyzerAgent
from agents.risk_scorer import RiskScorerAgent
from agents.aggregator import AggregatorAgent
from agents.evaluator import EvaluatorAgent


# -----------------------------
# STATE OBJECT (Shared memory)
# -----------------------------
class AMLState(TypedDict):
    entity: str
    plan: str
    articles: list
    analysis: str
    risk_score: float
    result: str


# -----------------------------
# BUILD GRAPH
# -----------------------------
def build_graph():

    workflow = StateGraph(AMLState)

    # add nodes
    workflow.add_node("supervisor", SupervisorAgent)
    workflow.add_node("guardrail", GuardrailAgent)
    workflow.add_node("planner", PlannerAgent)
    workflow.add_node("web_search", WebSearchAgent)
    workflow.add_node("news_analyzer", NewsAnalyzerAgent)
    workflow.add_node("risk_scorer", RiskScorerAgent)
    workflow.add_node("aggregator", AggregatorAgent)
    workflow.add_node("evaluator", EvaluatorAgent)

    # define flow
    workflow.set_entry_point("supervisor")

    workflow.add_edge("supervisor", "guardrail")
    workflow.add_edge("guardrail", "planner")
    workflow.add_edge("planner", "web_search")
    workflow.add_edge("web_search", "news_analyzer")
    workflow.add_edge("news_analyzer", "risk_scorer")
    workflow.add_edge("risk_scorer", "aggregator")
    workflow.add_edge("aggregator", "evaluator")

    workflow.add_edge("evaluator", END)

    return workflow.compile()


# create compiled graph
aml_graph = build_graph()