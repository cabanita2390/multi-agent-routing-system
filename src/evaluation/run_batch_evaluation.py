import json
from statistics import mean

from src.orchestrator import handle_query
from src.evaluation.evaluator import evaluate_response


def run_batch_evaluation():

    with open("test_queries.json", "r", encoding="utf-8") as f:
        test_queries = json.load(f)

    results = []

    print("\nRunning batch evaluation...\n")

    for i, item in enumerate(test_queries):

        question = item["question"]

        print(f"Query {i+1}: {question}")

        response = handle_query(question)

        scores = evaluate_response(question, response)

        print("Scores:", scores)
        print()

        results.append(scores)

    relevance_scores = [r["relevance"] for r in results]
    accuracy_scores = [r["accuracy"] for r in results]
    completeness_scores = [r["completeness"] for r in results]

    print("\n========== FINAL METRICS ==========\n")

    print("Average relevance:", round(mean(relevance_scores), 2))
    print("Average accuracy:", round(mean(accuracy_scores), 2))
    print("Average completeness:", round(mean(completeness_scores), 2))


if __name__ == "__main__":
    run_batch_evaluation()