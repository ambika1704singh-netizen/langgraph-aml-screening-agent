"""
LangGraph pipeline for AML screening
"""

from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END

from agents.supervisor import SupervisorAgent
from agents.guardrail import GuardrailAgent
from agents.planner import PlannerAgent
from agents.web_search import WebSearchAgent
from agents.news_analyzer import NewsAnalyzerAgent
from agents.risk_scorer import RiskScorerAgent
from agents.aggregator import AggregatorAgent
from agents.evaluator import EvaluatorAgent


# -----------------------------
# Shared State
# -----------------------------
class AMLState(TypedDict):

    entity: str
    plan: List[str]
    articles: List[Dict]
    analysis: List[str]
    risk_score: float
    result: Dict[str, Any]


# -----------------------------
# Initialize agents
# -----------------------------
supervisor = SupervisorAgent()
guardrail = GuardrailAgent()
planner = PlannerAgent()
web_search = WebSearchAgent()
news_analyzer = NewsAnalyzerAgent()
risk_scorer = RiskScorerAgent()
aggregator = AggregatorAgent()
evaluator = EvaluatorAgent()


# -----------------------------
# Graph Nodes
# -----------------------------
def supervisor_node(state: AMLState):

    result = supervisor.process(state["entity"])

    state["entity"] = result.get("entity", state["entity"])

    return state


def guardrail_node(state: AMLState):

    result = guardrail.check(state["entity"])

    if not result.get("allowed", True):
        state["result"] = {
            "blocked": True,
            "reason": result.get("reason", "Request blocked")
        }
        return state

    return state


def planner_node(state: AMLState):

    result = planner.create_plan(state["entity"])

    state["plan"] = result.get("plan", [])

    return state


def web_search_node(state: AMLState):

    result = web_search.search(state["entity"])

    state["articles"] = result.get("articles", [])

    return state


def analyzer_node(state: AMLState):

    result = news_analyzer.analyze(state["articles"])

    state["analysis"] = result.get("risk_events", [])

    return state


def risk_node(state: AMLState):

    result = risk_scorer.score(state["analysis"])

    state["risk_score"] = result.get("risk_score", 0)

    return state


def aggregator_node(state: AMLState):

    state["result"] = {
        "entity": state["entity"],
        "articles": state["articles"],
        "risk_events": state["analysis"],
        "risk_score": state["risk_score"]
    }

    return state


def evaluator_node(state: AMLState):

    evaluation = evaluator.evaluate(state["result"])

    state["result"]["evaluation"] = evaluation

    return state


# -----------------------------
# Build Graph
# -----------------------------
def build_graph():

    workflow = StateGraph(AMLState)

    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("guardrail", guardrail_node)
    workflow.add_node("planner", planner_node)
    workflow.add_node("web_search", web_search_node)
    workflow.add_node("news_analyzer", analyzer_node)
    workflow.add_node("risk_scorer", risk_node)
    workflow.add_node("aggregator", aggregator_node)
    workflow.add_node("evaluator", evaluator_node)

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


aml_graph = build_graph()