"""generate_emails.py - makes 60 SAMPLE (fake) support emails. Run: python generate_emails.py"""
import json
import random
from pathlib import Path

random.seed(42)  # same emails every time

NAMES = ["Ayesha", "Bilal", "Hina", "Imran", "Sana", "Usman", "Fatima", "Kamran", "Zara", "Tariq"]

TEMPLATES = {
    "loan_application": [
        ("Loan application", "Hello, I want to apply for a new loan of Rs {amt} for my small shop. What documents do I need?"),
        ("Loan eligibility", "Assalam o Alaikum, am I eligible for a loan? I run a tailoring business. Please tell me the process."),
        ("Increase loan amount", "I finished my last loan on time. Can I get a bigger loan of Rs {amt} now?"),
        ("Need business loan", "I would like to take a loan to buy a sewing machine. How can I apply?"),
        ("Loan documents", "Please tell me which documents are required for a new loan application."),
    ],
    "repayment": [
        ("Installment not showing", "I paid my installment of Rs {amt} yesterday but it is not showing in my account. Please confirm."),
        ("Due date", "What is the due date of my next installment?"),
        ("Remaining balance", "Please tell me how much balance is left on my loan."),
        ("How to pay", "How can I pay my monthly installment? Can I pay through mobile wallet?"),
        ("Payment receipt", "I need a receipt for my installment payment of Rs {amt}."),
    ],
    "complaint": [
        ("Rude staff", "The staff member at your branch was very rude to me today. I am very unhappy with this behaviour."),
        ("Wrong charge", "You charged me an extra fee of Rs {amt} that I do not understand. This is wrong, please fix it."),
        ("App not working", "Your app is not working for three days. I cannot log in. This is terrible service."),
        ("Delay in loan", "I applied weeks ago and nobody replied. I am very disappointed with the delay."),
        ("Complaint", "I want to complain about the long waiting time at the branch. Nobody helped me."),
    ],
    "general": [
        ("Branch timings", "What are the timings of your branch on Saturday?"),
        ("Office address", "Can you please send me the address of your nearest office?"),
        ("Thank you", "Thank you for your help last week. Your team was very kind."),
        ("Information", "I would like some general information about Roshan Microfinance and what you do."),
        ("Holiday", "Will your office be open on the public holiday next week?"),
    ],
}


def main():
    emails = []
    n = 1
    for round_number in range(3):  # 4 queues x 5 templates x 3 rounds = 60
        for queue, items in TEMPLATES.items():
            for subject, body in items:
                amt = random.choice([20000, 30000, 50000, 75000, 100000])
                emails.append({
                    "id": f"email_{n:02d}",
                    "from": f"{random.choice(NAMES).lower()}{random.randint(10, 99)}@example.com",
                    "subject": subject,
                    "body": body.format(amt=amt),
                })
                n += 1
    random.shuffle(emails)
    Path("data").mkdir(exist_ok=True)
    with open("data/sample_emails.json", "w", encoding="utf-8") as f:
        json.dump(emails, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(emails)} sample emails to data/sample_emails.json")


if __name__ == "__main__":
    main()
