from src.rag.rag_pipeline import run_rag_pipeline


def finance_agent(query: str) -> str:

    system_prompt = (
        "Eres un asistente del departamento financiero de una empresa SaaS. "
        "Debes responder únicamente usando la documentación proporcionada. "
        "Si la información no está en el contexto, di que no puedes encontrarla."
    )

    return run_rag_pipeline(query, "FINANCE", system_prompt)