from orchestrator import handle_query


def main():
    """
    Entry point for the multi-agent system.
    """

    print("Multi-Agent Support System")
    print("--------------------------")

    question = input("Enter your question: ")

    response = handle_query(question)

    print("\nResponse:")
    print(response)


if __name__ == "__main__":
    main()