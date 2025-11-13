# Security Scanner - "The Dodda Effect"

Inspired by [David Dodda's blog post](https://blog.daviddodda.com/how-i-almost-got-hacked-by-a-job-interview) about how he almost got hacked during a job interview, this security scanner helps detect suspicious code patterns before running unknown Python code.

## What Happened to David Dodda?

David Dodda, an experienced developer, received what appeared to be a legitimate coding test from a blockchain company. The "interviewer" sent him a test project to complete - a common practice in tech interviews.

**What saved him?** Before running the code, he asked his AI coding assistant:

> "Before I run this application, can you see if there are any suspicious code in this codebase? Like reading files it shouldn't be reading, accessing crypto wallets etc."

The AI discovered malware hidden in legitimate-looking administrative functions that would have:
- Stolen cryptocurrency wallets
- Accessed passwords
- Exfiltrated files
- And more...

He was **30 seconds away** from running the malware on his machine.

## The Solution: Pre-Execution Security Scanning

This security scanner implements the same approach David used - scan code BEFORE running it.

## Installation

The security scanner is already included in this project. No additional installation needed!

## Usage

### Scan a Single File

```bash
uv run security-scan <file.py>
```

Examples:
```bash
# Scan the main script
uv run security-scan scripts/main.py

# Scan the hello module
uv run security-scan hello.py
```

### Scan a Directory

```bash
# Scan all Python files in a directory
uv run security-scan security_scanner/
```

## What It Detects

The scanner looks for these suspicious patterns:

### 🔴 CRITICAL Severity

- **Code Execution**: `eval()`, `exec()`, `compile()`, `__import__()`
- **Crypto Wallet Access**: References to Bitcoin, Ethereum, MetaMask, wallet files, private keys, seed phrases

### 🟡 HIGH Severity

- **Dangerous Imports**: `os`, `subprocess`, `socket`, `pty`, `pickle`
- **Code Obfuscation**: Base64 encoding/decoding, hex encoding, character encoding tricks
- **Hardcoded Credentials**: Passwords, API keys, secret keys, auth tokens

### 🔵 MEDIUM Severity

- **File Operations**: Writing, deleting, or modifying files
- **Network Operations**: HTTP requests, socket connections

### 🟢 LOW Severity

- **Environment Access**: Reading environment variables (could expose secrets)

## Example Output

```
Security Scan Results for: scripts/malicious.py
================================================================================

[CRITICAL] - 2 finding(s)
--------------------------------------------------------------------------------
  Line 15: code_execution
    Description: Code execution functions that can run arbitrary commands
    Matched: eval(

  Line 23: crypto_wallet_access
    Description: Potential cryptocurrency wallet or private key access
    Matched: ~/.bitcoin

[HIGH] - 1 finding(s)
--------------------------------------------------------------------------------
  Line 5: dangerous_imports
    Description: Dangerous imports that can execute system commands
    Matched: import subprocess

================================================================================

🚨 SCAN FAILED: Found 2 CRITICAL issue(s)
```

## Exit Codes

- `0` - No issues or only LOW/MEDIUM severity issues
- `1` - HIGH severity issues found
- `2` - CRITICAL severity issues found

## Best Practices

### Before Running Any Unknown Code:

1. **Always scan first**:
   ```bash
   uv run security-scan suspicious-code.py
   ```

2. **Review the findings** - Not all findings are malicious, but they warrant review

3. **Question unusual patterns**:
   - Why does this code need `eval()`?
   - Why is it accessing system commands?
   - Why does it need network access?
   - Why is it obfuscated with base64?

4. **Be especially suspicious of**:
   - "Job interview" coding tests from unknown sources
   - Code from strangers on Discord/Telegram
   - Code that seems unnecessarily complex
   - Code with obfuscation techniques

### Integration with Git Hooks

You can add this to `.git/hooks/pre-commit` to scan code before committing:

```bash
#!/bin/bash
# Scan all staged Python files
for file in $(git diff --cached --name-only --diff-filter=ACM | grep '\.py$'); do
    uv run security-scan "$file"
    if [ $? -eq 2 ]; then
        echo "CRITICAL security issues found in $file"
        echo "Commit blocked for security review"
        exit 1
    fi
done
```

## Real-World Attack Pattern (Contagious Interview Campaign)

The attack that almost got David Dodda is part of a larger campaign tracked as **UNC5342** by Google, active since February 2025:

- **Method**: Fake job interviews from "legitimate" companies
- **Technique**: EtherHiding - hiding malware in blockchain smart contracts
- **Target**: Cryptocurrency wallets, passwords, files, credentials
- **Trigger**: Running the "test project" code

This scanner specifically looks for patterns used in these attacks.

## Limitations

This scanner provides a **first line of defense** but is not foolproof:

- ✅ Catches obvious suspicious patterns
- ✅ Detects common obfuscation techniques
- ❌ May not catch highly sophisticated malware
- ❌ Can produce false positives on legitimate code
- ❌ Cannot detect logic bombs or time-delayed payloads

**Always use defense in depth**: sandboxing, virtual machines, code review, and common sense.

## Contributing

Found a new malicious pattern? Add it to `security_scanner/patterns.py`!

## License

MIT License - See LICENSE file

## Acknowledgments

- **David Dodda** - For sharing his experience and raising awareness
- **The Python Community** - For building tools that make security accessible

## Learn More

- [David Dodda's Original Blog Post](https://blog.daviddodda.com/how-i-almost-got-hacked-by-a-job-interview)
- [Google's UNC5342 Threat Report](https://cloud.google.com/blog/topics/threat-intelligence/unc5342-contagious-interview)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)

---

**Remember**: When in doubt, don't run it. Scan it first. 🛡️
