"""
Confluence Wiki Markup Formatter Tool

This tool converts plain text and markdown-like text into Confluence wiki markup format.
It handles headings, lists, code blocks, links, tables, and other common formatting.
"""

import re
from typing import List, Dict, Tuple


class ConfluenceFormatter:
    """Converts text to Confluence wiki markup format"""
    
    def __init__(self):
        """Initialize the formatter with conversion rules"""
        # Confluence markup patterns
        self.markup_rules = [
            # Headers (convert # headers to h1. h2. etc.)
            (r'^#{6}\s+(.+)$', r'h6. \1'),
            (r'^#{5}\s+(.+)$', r'h5. \1'),
            (r'^#{4}\s+(.+)$', r'h4. \1'),
            (r'^#{3}\s+(.+)$', r'h3. \1'),
            (r'^#{2}\s+(.+)$', r'h2. \1'),
            (r'^#{1}\s+(.+)$', r'h1. \1'),
            
            # Bold and italic
            (r'\*\*(.+?)\*\*', r'*\1*'),  # **bold** -> *bold*
            (r'__(.+?)__', r'*\1*'),      # __bold__ -> *bold*
            (r'\*(.+?)\*', r'_\1_'),      # *italic* -> _italic_
            (r'_(.+?)_', r'_\1_'),        # _italic_ -> _italic_ (keep as is)
            
            # Code spans
            (r'`([^`]+)`', r'{{{\1}}}'),  # `code` -> {{{code}}}
            
            # Links
            (r'\[([^\]]+)\]\(([^)]+)\)', r'[\1|\2]'),  # [text](url) -> [text|url]
        ]
    
    def format_text(self, text: str) -> str:
        """Convert text to Confluence wiki markup"""
        lines = text.split('\n')
        formatted_lines = []
        
        i = 0
        while i < len(lines):
            line = lines[i].rstrip()
            
            # Handle code blocks
            if line.strip().startswith('```'):
                formatted_lines.append(self._format_code_block(lines, i))
                # Skip to end of code block
                i += 1
                while i < len(lines) and not lines[i].strip().startswith('```'):
                    i += 1
                i += 1  # Skip closing ```
                continue
            
            # Handle lists
            elif re.match(r'^\s*[-*+]\s+', line):
                formatted_lines.append(self._format_unordered_list_item(line))
            
            elif re.match(r'^\s*\d+\.\s+', line):
                formatted_lines.append(self._format_ordered_list_item(line))
            
            # Handle tables
            elif '|' in line and line.strip().startswith('|'):
                table_lines = []
                while i < len(lines) and '|' in lines[i]:
                    table_lines.append(lines[i])
                    i += 1
                formatted_lines.extend(self._format_table(table_lines))
                i -= 1  # Adjust for the increment at the end of the loop
            
            # Handle quotes
            elif line.strip().startswith('>'):
                formatted_lines.append(self._format_quote(line))
            
            # Handle horizontal rules
            elif re.match(r'^[-*_]{3,}$', line.strip()):
                formatted_lines.append('----')
            
            # Handle regular text with inline formatting
            else:
                formatted_lines.append(self._apply_inline_formatting(line))
            
            i += 1
        
        return '\n'.join(formatted_lines)
    
    def _apply_inline_formatting(self, text: str) -> str:
        """Apply inline formatting rules"""
        result = text
        
        for pattern, replacement in self.markup_rules:
            result = re.sub(pattern, replacement, result, flags=re.MULTILINE)
        
        return result
    
    def _format_code_block(self, lines: List[str], start_index: int) -> str:
        """Format a code block"""
        first_line = lines[start_index].strip()
        
        # Extract language if specified
        language = first_line[3:].strip() if len(first_line) > 3 else ''
        
        if language:
            return f'{{code:{language}}}'
        else:
            return '{code}'
    
    def _format_unordered_list_item(self, line: str) -> str:
        """Format an unordered list item"""
        # Count indentation level
        indent_match = re.match(r'^(\s*)', line)
        indent_level = len(indent_match.group(1)) // 2 if indent_match else 0
        
        # Extract content after the bullet
        content = re.sub(r'^\s*[-*+]\s+', '', line)
        
        # Create Confluence list markup
        bullets = '*' * (indent_level + 1)
        return f'{bullets} {content}'
    
    def _format_ordered_list_item(self, line: str) -> str:
        """Format an ordered list item"""
        # Count indentation level
        indent_match = re.match(r'^(\s*)', line)
        indent_level = len(indent_match.group(1)) // 2 if indent_match else 0
        
        # Extract content after the number
        content = re.sub(r'^\s*\d+\.\s+', '', line)
        
        # Create Confluence list markup
        bullets = '#' * (indent_level + 1)
        return f'{bullets} {content}'
    
    def _format_table(self, table_lines: List[str]) -> List[str]:
        """Format a markdown table to Confluence table"""
        if not table_lines:
            return []
        
        formatted_lines = []
        
        for i, line in enumerate(table_lines):
            # Skip separator lines (e.g., |---|---|)
            if re.match(r'^\s*\|[\s\-\|]*\|\s*$', line):
                continue
            
            # Clean up the line
            line = line.strip()
            if line.startswith('|') and line.endswith('|'):
                line = line[1:-1]  # Remove outer pipes
            
            # Split into cells and clean them
            cells = [cell.strip() for cell in line.split('|')]
            
            # Format as Confluence table row
            if i == 0 or (i == 1 and re.match(r'^\s*\|[\s\-\|]*\|\s*$', table_lines[1])):
                # Header row
                formatted_line = '||' + '||'.join(cells) + '||'
            else:
                # Data row
                formatted_line = '|' + '|'.join(cells) + '|'
            
            formatted_lines.append(formatted_line)
        
        return formatted_lines
    
    def _format_quote(self, line: str) -> str:
        """Format a quote line"""
        content = re.sub(r'^\s*>\s*', '', line)
        return f'bq. {content}'
    
    def add_confluence_macros(self, text: str, macros: Dict[str, str] = None) -> str:
        """Add common Confluence macros to the text"""
        if macros is None:
            macros = {
                'info': 'Add an info panel',
                'warning': 'Add a warning panel',
                'note': 'Add a note panel',
                'tip': 'Add a tip panel'
            }
        
        result = text
        
        # Look for macro patterns and convert them
        for macro_name, description in macros.items():
            # Convert [INFO: content] to {info}content{info}
            pattern = rf'\[{macro_name.upper()}:\s*([^\]]+)\]'
            replacement = f'{{{macro_name}}}\n\\1\n{{{macro_name}}}'
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return result
    
    def create_table_of_contents(self) -> str:
        """Generate a table of contents macro"""
        return '{toc}'
    
    def create_page_tree(self, root_page: str = None) -> str:
        """Generate a page tree macro"""
        if root_page:
            return f'{{pagetree:root={root_page}}}'
        else:
            return '{pagetree}'


# Tool function for LangChain integration
def format_for_confluence(text: str, add_toc: bool = False, add_macros: bool = True) -> str:
    """
    Convert text to Confluence wiki markup format.
    
    Args:
        text: The text to convert to Confluence markup
        add_toc: Whether to add a table of contents at the beginning
        add_macros: Whether to convert macro-style annotations
        
    Returns:
        Text formatted in Confluence wiki markup
    """
    formatter = ConfluenceFormatter()
    
    # Apply basic formatting
    result = formatter.format_text(text)
    
    # Add macros if requested
    if add_macros:
        result = formatter.add_confluence_macros(result)
    
    # Add table of contents if requested
    if add_toc:
        result = formatter.create_table_of_contents() + '\n\n' + result
    
    return result


def suggest_confluence_improvements(text: str) -> str:
    """
    Suggest Confluence-specific improvements for the text.
    
    Args:
        text: The text to analyze for Confluence improvements
        
    Returns:
        A formatted list of suggestions for better Confluence formatting
    """
    suggestions = []
    
    # Check for missing table of contents
    if len(re.findall(r'^h[1-6]\.', text, re.MULTILINE)) > 2:
        suggestions.append("Consider adding {toc} at the beginning for a table of contents")
    
    # Check for long code blocks without language specification
    code_blocks = re.findall(r'{code}', text)
    if code_blocks:
        suggestions.append("Specify language for code blocks: {code:python}, {code:java}, etc.")
    
    # Check for opportunities to use info panels
    if re.search(r'\b(note|important|warning|tip)\b', text, re.IGNORECASE):
        suggestions.append("Consider using info panels: {info}, {warning}, {note}, {tip}")
    
    # Check for opportunities to use page includes
    if 'see also' in text.lower() or 'related' in text.lower():
        suggestions.append("Consider using {include:PageName} to include related content")
    
    if not suggestions:
        return "✅ Text is well-formatted for Confluence!"
    
    result = "💡 Confluence Enhancement Suggestions:\n\n"
    for i, suggestion in enumerate(suggestions, 1):
        result += f"{i}. {suggestion}\n"
    
    return result


if __name__ == "__main__":
    # Test the Confluence formatter
    test_text = """
# Getting Started Guide

This is a **comprehensive guide** for new users.

## Prerequisites

Before you begin, make sure you have:

- Python 3.8 or higher
- Git installed
- A text editor

### Installation Steps

1. Clone the repository
2. Install dependencies
3. Configure settings

Here's a code example:

```python
def hello_world():
    print("Hello, World!")
```

[INFO: This is important information for users]

| Feature | Status | Notes |
|---------|--------|-------|
| Auth | Complete | Ready for production |
| API | In Progress | 80% complete |

> This is a quote from the documentation.

For more information, visit [our website](https://example.com).
    """
    
    print("Confluence Formatted Text:")
    print("=" * 50)
    formatted = format_for_confluence(test_text, add_toc=True)
    print(formatted)
    
    print("\n" + "=" * 50)
    print("Suggestions:")
    print(suggest_confluence_improvements(formatted))