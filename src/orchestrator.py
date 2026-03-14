from routing.intent_classifier import classify_intent
from routing.router import route_query

from agents.hr_agent import hr_agent
from agents.tech_agent import tech_agent
from agents.finance_agent import finance_agent


def handle_query(question: str) -> str:
    """
    Main orchestration function.
    Classifies the query, routes it, and calls the appropriate agent.
    """

    classification = classify_intent(question)

    agent_name = route_query(classification)

    if agent_name == "hr_agent":
        return hr_agent(question)

    if agent_name == "tech_agent":
        return tech_agent(question)

    if agent_name == "finance_agent":
        return finance_agent(question)

    raise ValueError(f"Unknown agent: {agent_name}")