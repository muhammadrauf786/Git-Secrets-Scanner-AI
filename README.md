# Git Secrets Scanner AI

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Git Secrets Scanner AI is an educational tool that scans a given directory or file for hardcoded secrets, API keys, and passwords. It uses regex patterns and Shannon entropy to find suspicious strings, and then uses OpenAI to verify if the context implies a genuine secret or a false positive (like a random HTML ID).

## Features
- **Regex & Entropy Checks:** Fast local scanning for potential secrets.
- **AI Context Verification:** Reduces false positives by analyzing the surrounding code (without sending the full secret).
- **Directory Scanning:** Recursively scans files in a codebase.
- **JSON Output:** Structured reporting of findings.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Scan a single file:
```bash
python src/secrets_scanner.py --path src/main.py
```

Scan a directory:
```bash
python src/secrets_scanner.py --path src/
```
