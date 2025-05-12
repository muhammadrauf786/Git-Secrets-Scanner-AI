# Product Requirements Document (PRD)

**Project Title:** Git Secrets Scanner AI
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** DevOps, Security Engineers, Software Developers.

## 1. Executive Summary & Objective
The Git Secrets Scanner AI is an educational tool that scans a given directory or codebase for hardcoded secrets, API keys, and passwords. It uses high-entropy detection and regex to find candidates, and utilizes OpenAI to verify if a candidate string is genuinely a sensitive credential or just a random hash/ID.

## 2. Core Features & Capabilities
- **File Parsing:** Recursively reads text/code files in a directory.
- **Regex & Entropy Detection:** Uses patterns (e.g., `sk_live_...`, `AKIA...`) and Shannon entropy to flag suspicious strings.
- **AI Verification:** Asks the LLM to analyze the context around the flagged string to reduce false positives (e.g., distinguishing an API key from an auto-generated HTML id).
- **Console Reporting:** JSON output of confirmed secrets.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `math`, `re`, `json`, `os`

### 3.1 Required Directory Structure
```text
Git_Secrets_Scanner_AI/
├── Git_Secrets_Scanner_AI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── secrets_scanner.py
└── tests/
    └── test_secrets_scanner.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Pre-commit hook / DevSecOps integration focus.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup base structure for secrets scanner`.
  - **Commit 2:** Message: `Add entropy calculation and regex matching`.
  - **Commit 3:** Message: `Integrate LLM context verification for secrets`.

## 5. Security & Edge Cases
- **Data Minimization:** Truncate or redact the actual secret before sending it to the LLM; only send the surrounding code context or a masked version of the string to avoid leaking real secrets to OpenAI.
- **Educational Scope:** Not a full replacement for tools like GitGuardian or truffleHog.
