"""Compare the triage tool's output with your own labels and print accuracy.

Usage: python scripts/evaluate.py data/test_emails.json test_results.json
"""
import json
import sys

QUEUES = {"loan", "repayment", "complaint", "general"}


def clean(queue):
    """Treat 'Loan Application', 'loan_application' and 'loan' as the same."""
    text = str(queue).strip().lower().replace("_", " ")
    return text.replace(" application", "")


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get("results", [])
    return data


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    tests = load(sys.argv[1])
    results = {r.get("subject"): r for r in load(sys.argv[2])}

    bad = [t["subject"] for t in tests if clean(t["label"]) not in QUEUES]
    if bad:
        sys.exit("Fill in a correct label for: " + ", ".join(bad))
    missing = [t["subject"] for t in tests
               if "queue" not in results.get(t["subject"], {})]
    if missing:
        sys.exit("No result found for: " + ", ".join(missing))

    wrong = []
    for t in tests:
        got = results[t["subject"]]["queue"]
        if clean(got) != clean(t["label"]):
            wrong.append((t, got))

    correct = len(tests) - len(wrong)
    print(f"Accuracy: {correct}/{len(tests)} = {100 * correct / len(tests):.1f}%")
    for t, got in wrong:
        print(f"\n{t['subject']}: {t['body']}")
        print(f"  correct: {t['label']} | tool said: {got}")


if __name__ == "__main__":
    main()
