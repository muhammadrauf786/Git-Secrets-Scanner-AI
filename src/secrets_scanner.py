import argparse
import math
import os
import re
import sys
import json

try:
    import openai
except ImportError:
    openai = None

def shannon_entropy(data: str) -> float:
    if not data:
        return 0
    entropy = 0
    for x in set(data):
        p_x = float(data.count(x)) / len(data)
        entropy += - p_x * math.log2(p_x)
    return entropy

def find_candidates(filepath: str) -> list:
    candidates = []
    # Match assignment-like structures looking for keys/tokens/passwords
    pattern = r'(?i)(?:key|token|secret|password|pwd|api_key)\s*[:=]\s*["\']([a-zA-Z0-9_\-\+]{16,})["\']'
    
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
        for i, line in enumerate(lines):
            matches = re.finditer(pattern, line)
            for match in matches:
                secret_val = match.group(1)
                entropy = shannon_entropy(secret_val)
                if entropy > 3.5:  # Arbitrary threshold for randomness
                    # Extract context (line before, current line, line after)
                    context_start = max(0, i - 1)
                    context_end = min(len(lines), i + 2)
                    context = "".join(lines[context_start:context_end])
                    
                    # Mask the actual secret for AI
                    masked_context = context.replace(secret_val, secret_val[:4] + "***")
                    
                    candidates.append({
                        "file": filepath,
                        "line": i + 1,
                        "entropy": round(entropy, 2),
                        "masked_secret": secret_val[:4] + "***",
                        "context": masked_context
                    })
    return candidates

def ai_verify_secret(context: str) -> str:
    if not openai:
        return "OpenAI not installed. Verification skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Verification skipped."

    openai.api_key = api_key
    
    prompt = f"Analyze the following code context. Is the masked string likely a real sensitive credential (like an API key or password) or just a benign identifier (like a random HTML id or dummy test data)? Answer 'REAL SECRET' or 'FALSE POSITIVE', followed by a brief reason.\n\nCode Context:\n{context}"
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a code security reviewer."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=40
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Git Secrets Scanner AI")
    parser.add_argument("--path", type=str, required=True, help="File or directory to scan")
    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"Error: {args.path} not found.")
        sys.exit(1)

    all_candidates = []
    
    if os.path.isfile(args.path):
        all_candidates.extend(find_candidates(args.path))
    else:
        for root, _, files in os.walk(args.path):
            for file in files:
                if file.endswith(('.py', '.js', '.json', '.env', '.txt', '.md')):
                    file_path = os.path.join(root, file)
                    all_candidates.extend(find_candidates(file_path))
                    
    results = []
    for cand in all_candidates:
        print(f"Candidate found in {cand['file']} (Entropy: {cand['entropy']}). Requesting AI Verification...")
        ai_result = ai_verify_secret(cand['context'])
        cand['ai_verification'] = ai_result
        del cand['context'] # Don't output full context in final JSON
        results.append(cand)
        
    if not results:
        print("No secrets found.")
    else:
        print("\n--- Secrets Scan Report ---")
        print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
