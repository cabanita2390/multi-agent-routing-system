from routing.intent_classifier import classify_intent
from routing.router import route_query
from agents.hr_agent import hr_agent


if __name__ == "__main__":

    question = "¿Cuántos días de vacaciones tengo al año?"

    classification = classify_intent(question)

    agent_name = route_query(classification)

    print("Department:", classification.department)
    print("Confidence:", classification.confidence)
    print("Reasoning:", classification.reasoning)
    print("Routed to agent:", agent_name)

    if agent_name == "hr_agent":
        response = hr_agent(question)
        print("Agent response:", response)