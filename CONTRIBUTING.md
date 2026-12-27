# Contributing

Thanks for your interest in the Git Secrets Scanner AI.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for detection or masking changes.
- Add tests for unquoted env, JSON, YAML, headers, and neighbouring secrets.
- Synthetic fixtures only, never real credentials.
