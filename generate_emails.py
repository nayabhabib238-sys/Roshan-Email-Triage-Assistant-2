
import json
from pathlib import Path

emails = {
    "loan application": [
        "I want to apply for a personal loan.",
        "What documents are needed for a business loan?",
        "How can I start a new loan application?",
        "Please explain your loan eligibility rules.",
        "Can students apply for a loan?",
        "I need information about the loan application process.",
        "How long does loan approval usually take?",
        "Can I apply for a small business loan?",
        "Where can I get a loan application form?",
        "Is there an age limit for loan applicants?",
        "Can I check my application status online?",
        "What is the minimum loan amount available?",
        "I want to know about your loan options.",
        "Do you offer loans to small shop owners?",
        "Please guide me about applying for my first loan."
    ],
    "repayment": [
        "When is my next installment due?",
        "How can I pay my monthly loan installment?",
        "Please send me my repayment schedule.",
        "I need a receipt for my recent payment.",
        "Can I pay my installment through a bank?",
        "What are the available repayment methods?",
        "How much do I need to pay this month?",
        "Can I pay my installment before the due date?",
        "Please explain the loan repayment process.",
        "Where can I deposit my monthly installment?",
        "I want to confirm my remaining loan balance.",
        "Can I get details of my previous payments?",
        "What happens if my payment is one day late?",
        "Please tell me my next payment date.",
        "How do I check my installment history?"
    ],
    "complaint": [
        "My loan application has been delayed without an update.",
        "I was charged twice for one payment.",
        "I am unhappy with the service at your branch.",
        "My submitted application form has been lost.",
        "An incorrect amount was deducted from my account.",
        "Nobody has responded to my complaint.",
        "Your staff gave me incorrect information.",
        "I have been waiting too long for a response.",
        "My account shows a transaction I did not authorize.",
        "I received poor treatment from customer support.",
        "My application was rejected without an explanation.",
        "I want to report a problem with your service.",
        "The amount deducted from my account is incorrect.",
        "I have contacted support several times without help.",
        "Please investigate the problem with my account."
    ],
    "general": [
        "What are your office opening hours?",
        "Where is your nearest branch?",
        "How can I contact customer support?",
        "Are your branches open on Saturdays?",
        "Please share your office address.",
        "Do you have a customer service helpline?",
        "Where can I find information about your services?",
        "Can you tell me your official website?",
        "What services does Roshan Microfinance provide?",
        "How can I give feedback about your service?",
        "Do you have a branch in my city?",
        "Please tell me your customer support hours.",
        "Where can I find your branch locations?",
        "Can you share your general contact information?",
        "I would like information about your organization."
    ]
}

result = []
number = 1

for queue, messages in emails.items():
    for message in messages:
        result.append({
            "id": f"EMAIL-{number:03}",
            "email": message,
            "queue": queue
        })
        number += 1

output_path = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "sample_emails.json"
)

with output_path.open("w", encoding="utf-8") as file:
    json.dump(result, file, indent=4, ensure_ascii=False)

print(f"Successfully generated {len(result)} unique sample emails.")
print(f"Saved to: {output_path}")
