"""
Style Guide Checker Tool

This tool checks text against predefined style guide rules.
It can detect issues like passive voice, contractions, long sentences, etc.
"""

import re
import json
from typing import List, Dict, Any
from pathlib import Path


class StyleIssue:
    """Represents a style guide violation"""
    
    def __init__(self, rule_id: str, rule_name: str, text: str, position: int, 
                 severity: str, suggestion: str):
        self.rule_id = rule_id
        self.rule_name = rule_name
        self.text = text
        self.position = position
        self.severity = severity
        self.suggestion = suggestion
    
    def __str__(self):
        return f"[{self.severity.upper()}] {self.rule_name}: {self.suggestion} (found: '{self.text}')"


class StyleChecker:
    """Checks text against style guide rules"""
    
    def __init__(self, rules_file: str = None):
        """Initialize with style rules from JSON file"""
        if rules_file is None:
            rules_file = Path(__file__).parent.parent / "config" / "style_rules.json"
        
        with open(rules_file, 'r') as f:
            self.rules_data = json.load(f)
        
        self.rules = self.rules_data['rules']
    
    def check_text(self, text: str) -> List[StyleIssue]:
        """Check text against all style rules and return issues found"""
        issues = []
        
        for rule in self.rules:
            rule_issues = self._check_rule(text, rule)
            issues.extend(rule_issues)
        
        return issues
    
    def _check_rule(self, text: str, rule: Dict[str, Any]) -> List[StyleIssue]:
        """Check text against a specific rule"""
        issues = []
        
        # Handle different types of rules
        if rule['id'] == 'sentence_length':
            issues.extend(self._check_sentence_length(text, rule))
        else:
            # Pattern-based rules
            if 'pattern' in rule:
                issues.extend(self._check_pattern(text, rule))
        
        return issues
    
    def _check_pattern(self, text: str, rule: Dict[str, Any]) -> List[StyleIssue]:
        """Check text against a regex pattern"""
        issues = []
        pattern = rule['pattern']
        
        for match in re.finditer(pattern, text, re.IGNORECASE):
            issue = StyleIssue(
                rule_id=rule['id'],
                rule_name=rule['name'],
                text=match.group(),
                position=match.start(),
                severity=rule['severity'],
                suggestion=rule['suggestion']
            )
            issues.append(issue)
        
        return issues
    
    def _check_sentence_length(self, text: str, rule: Dict[str, Any]) -> List[StyleIssue]:
        """Check for sentences that are too long"""
        issues = []
        max_words = rule['max_words']
        
        # Split text into sentences
        sentences = re.split(r'[.!?]+', text)
        
        position = 0
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence:
                word_count = len(sentence.split())
                if word_count > max_words:
                    issue = StyleIssue(
                        rule_id=rule['id'],
                        rule_name=rule['name'],
                        text=sentence[:50] + "..." if len(sentence) > 50 else sentence,
                        position=position,
                        severity=rule['severity'],
                        suggestion=f"{rule['suggestion']} ({word_count} words)"
                    )
                    issues.append(issue)
            
            position += len(sentence) + 1  # +1 for the delimiter
        
        return issues
    
    def format_report(self, issues: List[StyleIssue]) -> str:
        """Format issues into a readable report"""
        if not issues:
            return "✅ No style issues found!"
        
        report = f"Found {len(issues)} style issue(s):\n\n"
        
        # Group by severity
        errors = [i for i in issues if i.severity == 'error']
        warnings = [i for i in issues if i.severity == 'warning']
        
        if errors:
            report += "🚨 ERRORS:\n"
            for issue in errors:
                report += f"  • {issue}\n"
            report += "\n"
        
        if warnings:
            report += "⚠️  WARNINGS:\n"
            for issue in warnings:
                report += f"  • {issue}\n"
        
        return report


# Tool function for LangChain integration
def check_style_compliance(text: str) -> str:
    """
    Check text against style guide rules.
    
    Args:
        text: The text to check for style compliance
        
    Returns:
        A formatted report of style issues found
    """
    checker = StyleChecker()
    issues = checker.check_text(text)
    return checker.format_report(issues)


if __name__ == "__main__":
    # Test the style checker
    test_text = """
    I think that we shouldn't use contractions in our documentation. 
    The system was designed by our team to handle user authentication, and it's been implemented with security as the primary concern.
    This is a very long sentence that contains way too many words and should probably be broken down into multiple shorter sentences to improve readability and comprehension for our users who might be reading this documentation.
    """
    
    result = check_style_compliance(test_text)
    print(result)