from langgraph.graph import StateGraph, END
from typing import TypedDict, List, Dict, Any

# import agents
from agents.supervisor import SupervisorAgent
from agents.guardrail import GuardrailAgent
from agents.planner import PlannerAgent
from agents.web_search import WebSearchAgent
from agents.news_analyzer import NewsAnalyzerAgent
from agents.risk_scorer import RiskScorerAgent
from agents.aggregator import AggregatorAgent
from agents.evaluator import EvaluatorAgent


# -----------------------------
# STATE
# -----------------------------
class AMLState(TypedDict):
    entity: str
    plan: List[str]
    articles: List[Dict[str, Any]]
    analysis: str
    risk_score: float
    result: str


# -----------------------------
# AGENT INSTANCES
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
# NODE FUNCTIONS
# -----------------------------
def supervisor_node(state: AMLState):
    return supervisor(state)

def guardrail_node(state: AMLState):
    return guardrail(state)

def planner_node(state: AMLState):
    return planner(state)

def evaluator_node(state: AMLState):
    return evaluator(state)


def web_search_node(state: AMLState):
    result = web_search.search(state["entity"])
    state["articles"] = result.get("articles", [])
    return state


def news_analyzer_node(state: AMLState):
    result = news_analyzer.analyze(state["articles"])
    state["analysis"] = result.get("analysis", "")
    return state


def risk_scorer_node(state: AMLState):
    result = risk_scorer.score(state["analysis"])
    state["risk_score"] = result.get("risk_score", 0.0)
    return state


def aggregator_node(state: AMLState):
    result = aggregator.aggregate(
        state["entity"],
        state["articles"],
        state["analysis"],
        state["risk_score"],
    )

    state["result"] = result.get("result", "")
    return state


def evaluator_node(state: AMLState):
    return evaluator.run(state)


# -----------------------------
# BUILD GRAPH
# -----------------------------
def build_graph():

    workflow = StateGraph(AMLState)

    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("guardrail", guardrail_node)
    workflow.add_node("planner", planner_node)
    workflow.add_node("web_search", web_search_node)
    workflow.add_node("news_analyzer", news_analyzer_node)
    workflow.add_node("risk_scorer", risk_scorer_node)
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