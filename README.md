# Roshan Email Triage Assistant

Sorts Roshan Microfinance emails into four queues: loan application, repayment,
complaint, general. Unsure emails are flagged for human review.

## Confidence and Human Review

Confidence threshold: **0.75**

An email is marked `needs_review: true` if its confidence is below 0.75, if the
model says it is unsure, or if the model reply cannot be read.
All other emails are auto-assigned.

## Summary

<!-- summary start -->
Total emails: 66

Auto-assigned: 60

Flagged for review: 6
<!-- summary end -->

## How to run

1. Get a free API key from Groq.
2. `export GROQ_API_KEY=your_key` (never save the key in a file)
3. `python scripts/classify_emails.py`

Results are saved in `results.json`. To start again, delete that file.

## Test emails

`data/vague_emails.json` has six deliberately unclear emails to test the review flag.

## Accuracy Evaluation

The triage assistant was tested using 30 labelled sample emails from `data/test_emails.json`.

| Testing stage | Correct emails | Accuracy |
|---|---:|---:|
| Before prompt improvements | 27/30 | 90.0% |
| After first improvement | 29/30 | 96.7% |
| Final improved prompt | 30/30 | 100.0% |

**Final result:** The assistant correctly classified all 30 test emails in the final evaluation.

## Prompt Improvements

The following changes were made to improve classification:

1. Added clearer rules to distinguish complaints about loan applications from normal loan application queries.
2. Added a rule to classify lost application forms and delayed application complaints as `complaint`.
3. Added a rule to classify promotional-message preferences as `general`.
4. Added a rule to classify duplicate or unauthorized money deductions as `complaint`, rather than `repayment`.

## How to Run the Evaluation

Run the following commands in PowerShell:

```powershell
python scripts/classify_test.py
python scripts/evaluate.py data/test_emails.json test_results.json
```

The first command classifies the 30 test emails and saves the output in `test_results.json`. The second command compares the predicted queues with the labelled answers and calculates accuracy.

All test emails are sample data and do not contain real customer information.
## Generate Sample Emails

The project includes a Python script to generate 60 unique fictional sample emails across four queues:

- Loan Application
- Repayment
- Complaint
- General

To generate the sample emails, run:

```powershell
python scripts/generate_emails.py
```

The generated emails are saved in `data/sample_emails.json`. Each email record contains an ID, email text, and its labelled queue.

All emails are fictional sample data. No real customer information is used.

## Run the Classifier on Windows

First, set your Groq API key in PowerShell:

```powershell
$env:GROQ_API_KEY="your_api_key_here"## Handover Note

**What it does:** Sorts Roshan Microfinance emails into four queues: loan application, repayment, complaint, general. Each email gets a short summary and a confidence score from 0 to 1.

**How to run:** Run `python scripts/classify_emails.py`. Results are saved in `results.json`. The web page code is in the linked repository above.

**Review flag:** Emails with confidence below 0.75, or marked unsure, are flagged needs_review. A staff member should check them by hand.

**Known limitation:** Emails that mix two topics may still get a high confidence score and not be flagged, so staff should spot-check them.

```

Then run the classifier:

```powershell
python scripts/classify_emails.py
```

The classification results are saved in `results.json`.

## Run Tests and Evaluation

To classify the labelled test emails, run:

```powershell
python scripts/classify_test.py
```

To evaluate the predictions, run:

```powershell
python scripts/evaluate.py data/test_emails.json test_results.json
```

The evaluation checks the predicted queues against the labelled test data.
## Demo video

[Watch the demo](https://drive.google.com/file/d/1wRMT8f6PW2j9UAz7QMurOCTJl-yTwTNy/view?usp=sharing)

Web page code and handover note: https://github.com/nayabhabib238-sys/roshan_email_triage_assistant-3
