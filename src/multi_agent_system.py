from src.orchestrator import handle_query


def main():
    """
    Entry point for the multi-agent system.
    """

    print("Sistema de Soporte Multi-Agente")
    print("--------------------------")

    question = input("Ingresa tu pregunta: ")

    response = handle_query(question)

    print("\nRespuesta:")
    print(response)


if __name__ == "__main__":
    main()