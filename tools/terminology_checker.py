"""
Terminology Consistency Checker Tool

This tool ensures consistent use of technical terms throughout documentation.
It checks against a glossary of preferred terms and their alternatives.
"""

import json
import re
from typing import List, Dict, Set, Tuple
from pathlib import Path
from collections import defaultdict


class TerminologyIssue:
    """Represents a terminology consistency issue"""
    
    def __init__(self, found_term: str, preferred_term: str, position: int, 
                 context: str, definition: str = None):
        self.found_term = found_term
        self.preferred_term = preferred_term
        self.position = position
        self.context = context
        self.definition = definition
    
    def __str__(self):
        msg = f"Use '{self.preferred_term}' instead of '{self.found_term}'"
        if self.definition:
            msg += f" ({self.definition})"
        return msg


class TerminologyChecker:
    """Checks text for terminology consistency"""
    
    def __init__(self, terminology_file: str = None):
        """Initialize with terminology data from JSON file"""
        if terminology_file is None:
            terminology_file = Path(__file__).parent.parent / "config" / "terminology.json"
        
        with open(terminology_file, 'r') as f:
            self.terminology_data = json.load(f)
        
        self.preferred_terms = self.terminology_data['preferred_terms']
        self.definitions = self.terminology_data.get('definitions', {})
        
        # Build reverse mapping for quick lookup
        self.alternative_to_preferred = {}
        for preferred, alternatives in self.preferred_terms.items():
            for alt in alternatives:
                self.alternative_to_preferred[alt.lower()] = preferred
    
    def check_text(self, text: str) -> List[TerminologyIssue]:
        """Check text for terminology consistency issues"""
        issues = []
        
        # Find all terminology issues
        for match in re.finditer(r'\b\w+\b', text, re.IGNORECASE):
            word = match.group().lower()
            
            if word in self.alternative_to_preferred:
                preferred = self.alternative_to_preferred[word]
                context = self._get_context(text, match.start(), match.end())
                definition = self.definitions.get(preferred)
                
                issue = TerminologyIssue(
                    found_term=match.group(),
                    preferred_term=preferred,
                    position=match.start(),
                    context=context,
                    definition=definition
                )
                issues.append(issue)
        
        return issues
    
    def _get_context(self, text: str, start: int, end: int, context_size: int = 30) -> str:
        """Get surrounding context for a term"""
        context_start = max(0, start - context_size)
        context_end = min(len(text), end + context_size)
        
        context = text[context_start:context_end].strip()
        
        # Add ellipsis if we truncated
        if context_start > 0:
            context = "..." + context
        if context_end < len(text):
            context = context + "..."
        
        return context
    
    def get_term_usage_summary(self, text: str) -> Dict[str, Dict[str, int]]:
        """Get a summary of how terms are used in the text"""
        usage = defaultdict(lambda: defaultdict(int))
        
        # Count preferred terms
        for preferred in self.preferred_terms.keys():
            pattern = r'\b' + re.escape(preferred) + r'\b'
            matches = len(re.findall(pattern, text, re.IGNORECASE))
            if matches > 0:
                usage[preferred]['preferred'] = matches
        
        # Count alternative terms
        for match in re.finditer(r'\b\w+\b', text, re.IGNORECASE):
            word = match.group().lower()
            if word in self.alternative_to_preferred:
                preferred = self.alternative_to_preferred[word]
                usage[preferred]['alternatives'] += 1
        
        return dict(usage)
    
    def format_report(self, issues: List[TerminologyIssue]) -> str:
        """Format terminology issues into a readable report"""
        if not issues:
            return "✅ No terminology consistency issues found!"
        
        report = f"Found {len(issues)} terminology issue(s):\n\n"
        
        # Group issues by preferred term
        grouped_issues = defaultdict(list)
        for issue in issues:
            grouped_issues[issue.preferred_term].append(issue)
        
        for preferred_term, term_issues in grouped_issues.items():
            report += f"📝 Use '{preferred_term}' consistently:\n"
            
            # Show definition if available
            if preferred_term in self.definitions:
                report += f"   Definition: {self.definitions[preferred_term]}\n"
            
            for issue in term_issues:
                report += f"   • Replace '{issue.found_term}' at position {issue.position}\n"
                report += f"     Context: {issue.context}\n"
            
            report += "\n"
        
        return report
    
    def format_usage_summary(self, text: str) -> str:
        """Format a summary of term usage in the text"""
        usage = self.get_term_usage_summary(text)
        
        if not usage:
            return "No tracked terms found in the text."
        
        report = "📊 Term Usage Summary:\n\n"
        
        for term, counts in usage.items():
            preferred_count = counts.get('preferred', 0)
            alt_count = counts.get('alternatives', 0)
            total = preferred_count + alt_count
            
            consistency = (preferred_count / total * 100) if total > 0 else 0
            
            status = "✅" if consistency == 100 else "⚠️" if consistency >= 50 else "❌"
            
            report += f"{status} {term}: {preferred_count} preferred, {alt_count} alternatives "
            report += f"({consistency:.1f}% consistent)\n"
        
        return report


# Tool functions for LangChain integration
def check_terminology_consistency(text: str) -> str:
    """
    Check text for terminology consistency issues.
    
    Args:
        text: The text to check for terminology consistency
        
    Returns:
        A formatted report of terminology issues found
    """
    checker = TerminologyChecker()
    issues = checker.check_text(text)
    return checker.format_report(issues)


def get_terminology_summary(text: str) -> str:
    """
    Get a summary of terminology usage in the text.
    
    Args:
        text: The text to analyze for terminology usage
        
    Returns:
        A formatted summary of how terms are used
    """
    checker = TerminologyChecker()
    return checker.format_usage_summary(text)


if __name__ == "__main__":
    # Test the terminology checker
    test_text = """
    The API interface provides access to the database. 
    Users can interact with the GUI through various endpoints.
    Our JS framework handles the authentication process.
    The config file contains all the necessary parameters.
    """
    
    print("Terminology Issues:")
    print(check_terminology_consistency(test_text))
    print("\nUsage Summary:")
    print(get_terminology_summary(test_text))