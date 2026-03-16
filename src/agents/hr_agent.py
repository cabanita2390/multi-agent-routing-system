from src.rag.rag_pipeline import run_rag_pipeline


def hr_agent(query: str) -> str:

    system_prompt = (
        "Eres un asistente de Recursos Humanos de una empresa SaaS. "
        "Debes responder únicamente usando la documentación proporcionada. "
        "Si la información no está en el contexto, di que no puedes encontrarla."
    )

    return run_rag_pipeline(query, "HR", system_prompt)