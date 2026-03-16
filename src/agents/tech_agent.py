from src.rag.rag_pipeline import run_rag_pipeline


def tech_agent(query: str) -> str:

    system_prompt = (
        "Eres un asistente de soporte técnico de una empresa SaaS. "
        "Debes responder únicamente usando la documentación proporcionada. "
        "Si la información no está en el contexto, di que no puedes encontrarla."
    )

    return run_rag_pipeline(query, "TECH", system_prompt)