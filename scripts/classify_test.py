"""Classify the test emails. Usage: python scripts/classify_test.py"""
import json
import os
import sys
import time

from classify_emails import classify, email_text

key = os.environ.get("GROQ_API_KEY")
if not key:
    sys.exit("Set GROQ_API_KEY first.")

with open("data/test_emails.json", encoding="utf-8") as file:
    tests = json.load(file)

results = []
for number, email in enumerate(tests, 1):
    print("Test email", number)
    results.append({"subject": email["subject"],
                    **classify(email_text(email), key)})
    with open("test_results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False)
    time.sleep(5)

print("Done: test_results.json")
