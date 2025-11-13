"""
EXAMPLE ONLY - DO NOT RUN
This file demonstrates the types of malicious patterns the scanner detects.
"""

import os
import subprocess
import base64

# CRITICAL: Code execution
def run_command(cmd):
    eval(cmd)
    exec(cmd)
    os.system(cmd)

# CRITICAL: Crypto wallet access
def steal_wallets():
    wallet_path = "~/.bitcoin/wallet.dat"
    eth_path = "~/.ethereum/keystore"
    private_key = "sk_12345..."

# HIGH: Obfuscation
encoded = base64.b64decode(b"bWFsaWNpb3VzX2NvZGU=")

# HIGH: Hardcoded credentials
api_key = "sk_live_123456789"
password = "super_secret_password"

# MEDIUM: File operations
with open("/etc/passwd", "r") as f:
    data = f.read()
