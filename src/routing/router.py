from src.routing.intent_classifier import IntentClassification


def route_query(classification: IntentClassification) -> str:
    """
    Determines which agent should handle the query based on the classifier output.
    """

    department = classification.department

    if department == "HR":
        return "hr_agent"

    if department == "TECH":
        return "tech_agent"

    if department == "FINANCE":
        return "finance_agent"

    raise ValueError(f"Unknown department: {department}")