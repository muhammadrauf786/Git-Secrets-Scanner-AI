# Git Secrets Scanner AI: Quoted Assignment Lint, Honest Limits

A small Python lint that scans files for quoted assignments to names containing key, token, secret, password, pwd, or api_key, filters values by Shannon entropy above 3.5, and optionally asks a model whether the surrounding three lines look like a real credential. It is a teaching example of regex plus entropy plus model triage, not a replacement for gitleaks, TruffleHog, or platform push protection.

Full write-up: https://muhammadrauf.com/git-secrets-scanner-python-hardcoded-secrets/

## Honest scope, read first

Checked on 2026-12-27 with synthetic probes only, invented values, no real credential, no live model call. The quoted assignment case works: a 20 character random value was found at entropy 4.32 and masked to its first four characters. The limits are structural. There are no provider pattern rules, no private key header rule, no Git history walk, no staged diff, and no live verification. Unquoted environment lines, JSON objects, bearer headers, database connection strings, dotted or slashed tokens, short passwords, and passphrases with spaces are all missed. Varied placeholder text is flagged at entropy 3.89. Directory scans cover only Python, JavaScript, JSON, env, text, and Markdown files. Masking replaces only the candidate value, so a second secret on the same or neighbouring line travels to the model in plain text inside the context. Findings exit with code zero, banners print before the JSON report, and model verdicts are stored unparsed, so a false positive opinion suppresses nothing.

## Features

- One assignment regex with six variable name words and a sixteen character minimum
- Shannon entropy filter above 3.5, masked reporting with file and line
- Optional model triage on three lines of context, graceful skip without library or key
- File or recursive directory scan across six extensions
- Two unit tests covering entropy and candidate finding

## Installation

```bash
git clone https://github.com/muhammadrauf786/Git-Secrets-Scanner-AI.git
cd Git-Secrets-Scanner-AI
pip install -r requirements.txt
python src/secrets_scanner.py --path src/
```

Python 3.9 or newer. Set OPENAI_API_KEY only after fixing context masking, because neighbouring lines are sent verbatim apart from the candidate value. Synthetic fixtures only.

## What a real secrets workflow looks like

1. Rotate first: any credential that reached a remote, log, or model prompt is disclosed.
2. Scan history with gitleaks pattern rules and TruffleHog live verification, with a reviewed baseline.
3. Block at push time with platform push protection, keep pre-commit scanning as early warning, CI as backstop.
4. Store secrets in a manager or CI secret store and inject at runtime.
5. Allowlist test fixtures by fingerprint with a reviewed reason.

## Testing

```bash
python -m unittest discover -s tests -v
```

Two tests pass. Needed coverage: unquoted env, JSON, YAML, headers, connection strings, dotted and slashed tokens, short passwords, passphrases, placeholders, and neighbouring secret masking.

## Limitations

- One quoted assignment pattern, no provider rules, formats, or key files
- Working tree only, no Git history, staged diff, or deleted file coverage
- Six file extensions, findings exit zero, banners break JSON parsing
- Context masking leaks neighbouring secrets, paths go to the model
- Model verdict unparsed, no deduplication, hardcoded model, unpinned dependency

## Contributing

See CONTRIBUTING.md. Coverage and masking work comes before new commentary. Synthetic fixtures only, never real credentials.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
