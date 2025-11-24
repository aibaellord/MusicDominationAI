#!/usr/bin/env python3
"""
Security Audit Script
Comprehensive security checks for all components.
"""

import sys
from pathlib import Path
import importlib.util
import ast
import re

# Add project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class SecurityAuditor:
    """Security auditor for code analysis."""
    
    def __init__(self):
        self.issues = []
        self.warnings = []
    
    def check_input_validation(self, file_path: Path):
        """Check for input validation."""
        try:
            content = file_path.read_text()
            
            # Check for dangerous functions without validation
            dangerous_patterns = [
                (r'eval\s*\(', 'Use of eval() - security risk'),
                (r'exec\s*\(', 'Use of exec() - security risk'),
                (r'subprocess\.call\s*\(', 'subprocess.call() without shell=False'),
                (r'os\.system\s*\(', 'os.system() - use subprocess instead'),
                (r'pickle\.loads\s*\(', 'pickle.loads() - deserialization risk'),
            ]
            
            for pattern, message in dangerous_patterns:
                if re.search(pattern, content):
                    self.warnings.append({
                        "file": str(file_path),
                        "issue": message,
                        "severity": "medium",
                    })
        except Exception as e:
            self.issues.append({
                "file": str(file_path),
                "issue": f"Error reading file: {e}",
                "severity": "low",
            })
    
    def check_sql_injection(self, file_path: Path):
        """Check for SQL injection vulnerabilities."""
        try:
            content = file_path.read_text()
            
            # Check for string formatting in SQL queries
            if 'sql' in content.lower() or 'query' in content.lower():
                patterns = [
                    (r'f["\'].*SELECT.*\{', 'f-string in SQL query - SQL injection risk'),
                    (r'\.format\s*\(.*SELECT', 'format() in SQL query - SQL injection risk'),
                    (r'%\s*\(.*SELECT', '% formatting in SQL query - SQL injection risk'),
                ]
                
                for pattern, message in patterns:
                    if re.search(pattern, content, re.IGNORECASE):
                        self.issues.append({
                            "file": str(file_path),
                            "issue": message,
                            "severity": "high",
                        })
        except Exception as e:
            pass
    
    def check_authentication(self, file_path: Path):
        """Check for authentication/authorization."""
        try:
            content = file_path.read_text()
            
            # Check for API endpoints without auth
            if 'def ' in content and ('@app.' in content or 'router.' in content):
                # Check if auth is present
                if 'auth' not in content.lower() and 'token' not in content.lower():
                    # Might be okay, just a warning
                    if '/api/' in str(file_path) or 'endpoint' in content.lower():
                        self.warnings.append({
                            "file": str(file_path),
                            "issue": "API endpoint - verify authentication is implemented",
                            "severity": "medium",
                        })
        except Exception as e:
            pass
    
    def check_encryption(self, file_path: Path):
        """Check for proper encryption usage."""
        try:
            content = file_path.read_text()
            
            # Check for plaintext passwords/secrets
            patterns = [
                (r'password\s*=\s*["\'][^"\']+["\']', 'Hardcoded password found'),
                (r'api_key\s*=\s*["\'][^"\']+["\']', 'Hardcoded API key found'),
                (r'secret\s*=\s*["\'][^"\']+["\']', 'Hardcoded secret found'),
            ]
            
            for pattern, message in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    self.issues.append({
                        "file": str(file_path),
                        "issue": message,
                        "severity": "high",
                    })
        except Exception as e:
            pass
    
    def audit_directory(self, directory: Path):
        """Audit all Python files in directory."""
        python_files = list(directory.rglob("*.py"))
        
        print(f"Auditing {len(python_files)} Python files in {directory}...")
        
        for file_path in python_files:
            # Skip test files for now
            if 'test' in str(file_path) or '__pycache__' in str(file_path):
                continue
            
            self.check_input_validation(file_path)
            self.check_sql_injection(file_path)
            self.check_authentication(file_path)
            self.check_encryption(file_path)
    
    def generate_report(self):
        """Generate security audit report."""
        print("\n" + "=" * 60)
        print("SECURITY AUDIT REPORT")
        print("=" * 60)
        
        # High severity issues
        high_issues = [i for i in self.issues if i["severity"] == "high"]
        if high_issues:
            print("\n🔴 HIGH SEVERITY ISSUES:")
            for issue in high_issues:
                print(f"  {issue['file']}: {issue['issue']}")
        else:
            print("\n✅ No high severity issues found")
        
        # Medium severity issues
        medium_issues = [i for i in self.issues if i["severity"] == "medium"]
        medium_warnings = [w for w in self.warnings if w["severity"] == "medium"]
        all_medium = medium_issues + medium_warnings
        
        if all_medium:
            print("\n🟡 MEDIUM SEVERITY ISSUES/WARNINGS:")
            for issue in all_medium:
                print(f"  {issue['file']}: {issue['issue']}")
        else:
            print("\n✅ No medium severity issues found")
        
        # Summary
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Total Issues: {len(self.issues)}")
        print(f"Total Warnings: {len(self.warnings)}")
        print(f"High Severity: {len(high_issues)}")
        print(f"Medium Severity: {len(all_medium)}")
        
        return {
            "total_issues": len(self.issues),
            "total_warnings": len(self.warnings),
            "high_severity": len(high_issues),
            "medium_severity": len(all_medium),
            "issues": self.issues,
            "warnings": self.warnings,
        }


def main():
    """Run security audit."""
    auditor = SecurityAuditor()
    
    # Audit key directories
    directories = [
        Path("modules"),
        Path("api"),
        Path("dsp"),
        Path("ai"),
    ]
    
    for directory in directories:
        dir_path = project_root / directory
        if dir_path.exists():
            auditor.audit_directory(dir_path)
    
    # Generate report
    report = auditor.generate_report()
    
    return report


if __name__ == "__main__":
    main()








