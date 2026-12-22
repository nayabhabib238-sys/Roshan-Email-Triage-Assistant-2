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
