from src.routing.intent_classifier import classify_intent
from src.routing.router import route_query

from src.agents.hr_agent import hr_agent
from src.agents.tech_agent import tech_agent
from src.agents.finance_agent import finance_agent

from langfuse import Langfuse
from src.config import (
    LANGFUSE_PUBLIC_KEY,
    LANGFUSE_SECRET_KEY,
    LANGFUSE_HOST
)

# Initialize Langfuse client
langfuse = Langfuse(
    public_key=LANGFUSE_PUBLIC_KEY,
    secret_key=LANGFUSE_SECRET_KEY,
    host=LANGFUSE_HOST
)


def handle_query(question: str) -> str:
    """
    Classifies the query, routes it, and calls the appropriate agent.
    """

    # Create an observation for the entire request
    with langfuse.start_as_current_observation(name="user_query", input=question) as trace:

        # Step 1 — Intent classification
        with langfuse.start_as_current_observation(name="intent_classification") as obs1:
            classification = classify_intent(question)
            obs1.update(metadata={
                "department": classification.department,
                "confidence": classification.confidence,
                "reasoning": classification.reasoning
            })

        # Step 2 — Routing
        with langfuse.start_as_current_observation(name="routing_decision") as obs2:
            agent_name = route_query(classification)
            obs2.update(metadata={
                "selected_agent": agent_name
            })

        # Step 3 — Agent execution
        with langfuse.start_as_current_observation(name=f"agent_execution_{agent_name}") as obs_agent:
            if agent_name == "hr_agent":
                response = hr_agent(question)
            elif agent_name == "tech_agent":
                response = tech_agent(question)
            elif agent_name == "finance_agent":
                response = finance_agent(question)
            else:
                raise ValueError(f"Unknown agent: {agent_name}")
            
            obs_agent.update(output=response)

        # Step 4 — Final output
        with langfuse.start_as_current_observation(name="final_response") as obs3:
            obs3.update(metadata={"response": response})

        trace.update(output=response)

    # Flush trace queue to ensure traces are delivered before terminating
    langfuse.flush()

    return response