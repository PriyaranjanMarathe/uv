"""CLI interface for the security scanner."""

import sys
from pathlib import Path
from .scanner import SecurityScanner


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: uv run security-scan <file.py>")
        print("\nScans a Python file for suspicious code patterns.")
        print("\nExample:")
        print("  uv run security-scan scripts/main.py")
        print("  uv run security-scan hello.py")
        sys.exit(1)

    file_path = sys.argv[1]

    # Handle glob patterns or directories
    path = Path(file_path)
    files_to_scan = []

    if path.is_file():
        files_to_scan.append(path)
    elif path.is_dir():
        # Scan all .py files in directory
        files_to_scan = list(path.rglob("*.py"))
    else:
        print(f"Error: '{file_path}' is not a valid file or directory")
        sys.exit(1)

    if not files_to_scan:
        print(f"No Python files found in '{file_path}'")
        sys.exit(0)

    # Scan each file
    total_critical = 0
    total_high = 0
    total_medium = 0

    for file in files_to_scan:
        scanner = SecurityScanner()
        findings = scanner.scan_file(str(file))
        scanner.print_findings(str(file))

        # Count severity levels
        for finding in findings:
            severity = finding.get("severity", "")
            if severity == "CRITICAL":
                total_critical += 1
            elif severity == "HIGH":
                total_high += 1
            elif severity == "MEDIUM":
                total_medium += 1

    # Exit with appropriate code
    if total_critical > 0:
        print(f"\n🚨 SCAN FAILED: Found {total_critical} CRITICAL issue(s)")
        sys.exit(2)
    elif total_high > 0:
        print(f"\n⚠️  SCAN WARNING: Found {total_high} HIGH severity issue(s)")
        sys.exit(1)
    elif total_medium > 0:
        print(f"\n✓ Scan completed with {total_medium} MEDIUM severity issue(s)")
        sys.exit(0)
    else:
        print("\n✓ Scan completed successfully - no issues found!")
        sys.exit(0)


if __name__ == "__main__":
    main()
