"""Main security scanner implementation."""

import ast
from pathlib import Path
from typing import List, Dict, Any
from .patterns import compile_patterns


class SecurityScanner:
    """Scans Python code for suspicious patterns."""

    def __init__(self):
        self.compiled_patterns = compile_patterns()
        self.findings = []

    def scan_file(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Scan a Python file for suspicious patterns.

        Args:
            file_path: Path to the Python file to scan

        Returns:
            List of findings, each containing category, line number, and matched text
        """
        self.findings = []
        path = Path(file_path)

        if not path.exists():
            return [{"error": f"File not found: {file_path}"}]

        if not path.suffix == ".py":
            return [{"error": f"Not a Python file: {file_path}"}]

        try:
            content = path.read_text()
        except Exception as e:
            return [{"error": f"Could not read file: {e}"}]

        # Scan line by line
        lines = content.split("\n")
        for line_num, line in enumerate(lines, start=1):
            self._scan_line(line, line_num)

        # Also try to parse AST for deeper analysis
        try:
            tree = ast.parse(content)
            self._scan_ast(tree)
        except SyntaxError:
            self.findings.append({
                "category": "syntax_error",
                "severity": "INFO",
                "line": 0,
                "description": "File has syntax errors - could not perform AST analysis",
                "matched_text": "",
            })

        return self.findings

    def _scan_line(self, line: str, line_num: int):
        """Scan a single line for suspicious patterns."""
        for category, data in self.compiled_patterns.items():
            for regex in data["regex_list"]:
                match = regex.search(line)
                if match:
                    self.findings.append({
                        "category": category,
                        "severity": data["severity"],
                        "line": line_num,
                        "description": data["description"],
                        "matched_text": match.group(0),
                    })

    def _scan_ast(self, tree: ast.AST):
        """Perform AST-based analysis for deeper inspection."""
        for node in ast.walk(tree):
            # Check for dangerous function calls
            if isinstance(node, ast.Call):
                func_name = self._get_func_name(node.func)
                if func_name in ["eval", "exec", "compile", "__import__"]:
                    self.findings.append({
                        "category": "ast_dangerous_call",
                        "severity": "CRITICAL",
                        "line": node.lineno if hasattr(node, "lineno") else 0,
                        "description": f"Dangerous function call detected: {func_name}",
                        "matched_text": func_name,
                    })

    def _get_func_name(self, node) -> str:
        """Extract function name from AST node."""
        if isinstance(node, ast.Name):
            return node.id
        elif isinstance(node, ast.Attribute):
            return f"{self._get_func_name(node.value)}.{node.attr}"
        return ""

    def get_severity_color(self, severity: str) -> str:
        """Get ANSI color code for severity level."""
        colors = {
            "CRITICAL": "\033[91m",  # Red
            "HIGH": "\033[93m",      # Yellow
            "MEDIUM": "\033[94m",    # Blue
            "LOW": "\033[92m",       # Green
            "INFO": "\033[90m",      # Gray
        }
        return colors.get(severity, "\033[0m")

    def print_findings(self, file_path: str):
        """Print findings in a human-readable format."""
        reset = "\033[0m"
        bold = "\033[1m"

        if not self.findings:
            print(f"{bold}✓ No suspicious patterns found in {file_path}{reset}")
            return

        print(f"\n{bold}Security Scan Results for: {file_path}{reset}\n")
        print(f"{'='*80}")

        # Group by severity
        severity_order = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"]
        grouped = {}
        for finding in self.findings:
            severity = finding.get("severity", "INFO")
            if severity not in grouped:
                grouped[severity] = []
            grouped[severity].append(finding)

        # Print by severity
        for severity in severity_order:
            if severity not in grouped:
                continue

            color = self.get_severity_color(severity)
            print(f"\n{color}{bold}[{severity}]{reset} - {len(grouped[severity])} finding(s)")
            print(f"{'-'*80}")

            for finding in grouped[severity]:
                if "error" in finding:
                    print(f"  {color}ERROR:{reset} {finding['error']}")
                else:
                    line = finding.get("line", 0)
                    category = finding.get("category", "unknown")
                    description = finding.get("description", "")
                    matched = finding.get("matched_text", "")

                    print(f"  Line {line}: {color}{category}{reset}")
                    print(f"    Description: {description}")
                    print(f"    Matched: {bold}{matched}{reset}")
                    print()

        print(f"{'='*80}\n")

        # Summary
        critical_count = len(grouped.get("CRITICAL", []))
        high_count = len(grouped.get("HIGH", []))

        if critical_count > 0 or high_count > 0:
            print(f"{self.get_severity_color('CRITICAL')}{bold}⚠ WARNING: Found {critical_count} CRITICAL and {high_count} HIGH severity issues!{reset}")
            print(f"{bold}Consider reviewing this code carefully before running it.{reset}\n")
