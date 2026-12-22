"""Sort emails into queues and flag unsure ones for human review."""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

THRESHOLD = 0.75
MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")
QUEUES = ["loan application", "repayment", "complaint", "general"]

with open("prompts/classify_prompt.txt", encoding="utf-8") as prompt_file:
    PROMPT = prompt_file.read()


def ask_model(text, key):
    body = {
        "model": MODEL,
        "temperature": 0,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": text},
        ],
    }
    request = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={
            "Authorization": "Bearer " + key,
            "Content-Type": "application/json",
            "User-Agent": "roshan-triage/1.0",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        reply = json.load(response)
    return reply["choices"][0]["message"]["content"]


def make_result(reply):
    """Turn the model reply into a result. Anything broken goes to review."""
    try:
        data = json.loads(reply)
        queue = str(data["queue"]).strip().lower()
        confidence = float(data["confidence"])
        summary = str(data["summary"])
        unsure = summary.upper().startswith("UNSURE")
        if queue not in QUEUES or not 0 <= confidence <= 1:
            raise ValueError("bad queue or confidence")
    except (ValueError, KeyError, TypeError, AttributeError):
        return {"queue": "general", "summary": "Could not read model reply",
                "confidence": 0.0, "needs_review": True}
    return {"queue": queue, "summary": summary, "confidence": confidence,
            "needs_review": unsure or confidence < THRESHOLD}


def email_text(email):
    if isinstance(email, str):
        return email
    parts = [str(value) for name, value in email.items()
             if name.lower() in ("subject", "body", "text", "email", "content", "message")]
    if not parts:
        sys.exit("Email fields not recognised: " + ", ".join(email))
    return "\n".join(parts)


def load_emails():
    emails = []
    for path in ("data/sample_emails.json", "data/vague_emails.json"):
        if not os.path.exists(path):
            sys.exit("Missing file: " + path)
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, dict):
            data = data["emails"]
        emails += [email_text(email) for email in data]
    return emails


def classify(text, key):
    for attempt in range(5):
        try:
            return make_result(ask_model(text, key))
        except urllib.error.HTTPError as error:
            if error.code == 400:
                return make_result("")
            if error.code != 429 and error.code < 500:
                sys.exit(f"API error {error.code}: {error.read().decode()}")
            wait = 20 * (attempt + 1)
        except (urllib.error.URLError, TimeoutError):
            wait = 10
        print(f"  waiting {wait} seconds...")
        time.sleep(wait)
    sys.exit("API limit reached or no internet. Run again later; progress is saved.")


def update_readme(results):
    flagged = sum(r["needs_review"] for r in results)
    block = (f"<!-- summary start -->\nTotal emails: {len(results)}\n\n"
             f"Auto-assigned: {len(results) - flagged}\n\n"
             f"Flagged for review: {flagged}\n<!-- summary end -->")
    with open("README.md", encoding="utf-8") as file:
        readme = file.read()
    readme = re.sub(r"<!-- summary start -->.*?<!-- summary end -->",
                    lambda match: block, readme, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as file:
        file.write(readme)
    print(block.replace("<!-- summary start -->\n", "").replace("\n<!-- summary end -->", ""))


def main():
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        sys.exit("Set GROQ_API_KEY first.")
    results = []
    if os.path.exists("results.json"):
        with open("results.json", encoding="utf-8") as file:
            results = json.load(file)
    done = {r["email"] for r in results}
    for number, text in enumerate(load_emails(), 1):
        if text in done:
            continue
        print("Email", number)
        results.append({"email": text, **classify(text, key)})
        done.add(text)
        with open("results.json", "w", encoding="utf-8") as file:
            json.dump(results, file, indent=2, ensure_ascii=False)
        time.sleep(5)
    update_readme(results)


if __name__ == "__main__":
    main()
