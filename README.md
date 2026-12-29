# CCDV-F Hourly Telegram Quiz Bot

Automated Telegram quiz bot that posts one scenario-based **Claude Certified Developer – Foundations (CCDV-F)** practice question every hour at `:54` UTC using **GitHub Actions** and **Python** (zero cost, zero external dependencies).

Each post includes:
1. An **anonymous Telegram quiz poll** with instant feedback.
2. A **spoiler-formatted follow-up message** containing the answer, domain category, exam weightage, explanation, revision note, and official documentation link.

---

## Architecture & Files

```text
├── .github/
│   └── workflows/
│       └── hourly_quiz.yml   # Runs every hour at :54 UTC + manual trigger
├── post_quiz.py              # Pure Python (urllib) poster + spoiler formatter
├── questions.json            # 70 CCDV-F questions aligned to Exam Guide v1.1
├── state.json                # Tracks next question index (auto-updated by bot)
└── README.md
