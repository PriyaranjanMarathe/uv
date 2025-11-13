"""Suspicious code patterns to detect."""

import re

SUSPICIOUS_PATTERNS = {
    "dangerous_imports": {
        "patterns": [
            r"import\s+os(?:\s|$|\.)",
            r"from\s+os\s+import",
            r"import\s+subprocess",
            r"from\s+subprocess\s+import",
            r"import\s+socket",
            r"from\s+socket\s+import",
            r"import\s+pty",
            r"from\s+pty\s+import",
            r"import\s+pickle",
            r"from\s+pickle\s+import",
        ],
        "severity": "HIGH",
        "description": "Dangerous imports that can execute system commands or network operations",
    },
    "code_execution": {
        "patterns": [
            r"\beval\s*\(",
            r"\bexec\s*\(",
            r"\bcompile\s*\(",
            r"__import__\s*\(",
            r"os\.system\s*\(",
            r"os\.popen\s*\(",
            r"subprocess\.call\s*\(",
            r"subprocess\.run\s*\(",
            r"subprocess\.Popen\s*\(",
        ],
        "severity": "CRITICAL",
        "description": "Code execution functions that can run arbitrary commands",
    },
    "file_operations": {
        "patterns": [
            r"open\s*\([^)]*['\"]w['\"]",
            r"open\s*\([^)]*['\"]a['\"]",
            r"\.write\s*\(",
            r"os\.remove\s*\(",
            r"os\.unlink\s*\(",
            r"shutil\.rmtree\s*\(",
            r"os\.chmod\s*\(",
            r"pathlib\.Path\([^)]*\)\.write",
        ],
        "severity": "MEDIUM",
        "description": "File operations that modify or delete files",
    },
    "network_operations": {
        "patterns": [
            r"urllib\.request\.urlopen\s*\(",
            r"requests\.get\s*\(",
            r"requests\.post\s*\(",
            r"socket\.socket\s*\(",
            r"socket\.connect\s*\(",
            r"http\.client\.HTTP",
        ],
        "severity": "MEDIUM",
        "description": "Network operations that connect to external servers",
    },
    "crypto_wallet_access": {
        "patterns": [
            r"\.bitcoin",
            r"\.ethereum",
            r"\.metamask",
            r"wallet\.dat",
            r"private.*key",
            r"mnemonic",
            r"seed.*phrase",
            r"~\/\.bitcoin",
            r"~\/\.ethereum",
            r"AppData.*wallet",
        ],
        "severity": "CRITICAL",
        "description": "Potential cryptocurrency wallet or private key access",
    },
    "credential_patterns": {
        "patterns": [
            r"password\s*=\s*['\"]",
            r"api[_-]?key\s*=\s*['\"]",
            r"secret[_-]?key\s*=\s*['\"]",
            r"auth[_-]?token\s*=\s*['\"]",
            r"access[_-]?token\s*=\s*['\"]",
            r"private[_-]?key\s*=\s*['\"]",
        ],
        "severity": "HIGH",
        "description": "Hardcoded credentials or API keys",
    },
    "environment_access": {
        "patterns": [
            r"os\.environ",
            r"os\.getenv\s*\(",
            r"\.env",
            r"environment\s+variables",
        ],
        "severity": "LOW",
        "description": "Access to environment variables (could expose secrets)",
    },
    "obfuscation": {
        "patterns": [
            r"base64\.b64decode\s*\(",
            r"\.decode\s*\(\s*['\"]hex['\"]",
            r"\.decode\s*\(\s*['\"]base64['\"]",
            r"\\x[0-9a-fA-F]{2}",
            r"chr\s*\(\s*\d+\s*\)",
        ],
        "severity": "HIGH",
        "description": "Code obfuscation techniques (often used to hide malicious code)",
    },
}


def compile_patterns():
    """Compile all regex patterns for efficient matching."""
    compiled = {}
    for category, data in SUSPICIOUS_PATTERNS.items():
        compiled[category] = {
            "regex_list": [re.compile(pattern, re.IGNORECASE) for pattern in data["patterns"]],
            "severity": data["severity"],
            "description": data["description"],
        }
    return compiled
