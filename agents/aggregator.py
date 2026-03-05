"""Aggregator Agent."""

from typing import Dict, Any


class AggregatorAgent:

    def aggregate(self, entity, articles, risks, score):

        return {
            "entity": entity,
            "articles": articles,
            "risk_events": risks,
            "risk_score": score.get("risk_score"),
            "risk_level": score.get("risk_level")
        }