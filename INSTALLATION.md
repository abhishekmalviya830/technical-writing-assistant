# Installation and Usage Guide

## Quick Setup (5 minutes)

### 1. Install Dependencies

```bash
# Navigate to the project directory
cd technical-writing-assistant

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Set Up OpenAI API Key

**Option A: Environment Variable**
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

**Option B: .env File**
```bash
# Copy the example file
cp env_example.txt .env

# Edit .env and add your API key
OPENAI_API_KEY=your-openai-api-key-here
```

### 3. Test Installation

```bash
# Check if everything is working
python main.py tools

# Test with a sample document
python main.py check samples/sample_document.txt
```

## Usage Examples

### Basic Document Checking
```bash
# Check a document for all issues
python main.py check my_document.txt

# Save results to a file
python main.py check my_document.txt --output results.txt

# Skip certain checks
python main.py check my_document.txt --no-style --confluence
```

### Specific Checks
```bash
# Style check only
python main.py style my_document.txt

# Terminology check only  
python main.py terminology my_document.txt

# Format for Confluence
python main.py format my_document.txt --toc --output confluence_version.txt
```

### Interactive Mode
```bash
# Start a conversation with the assistant
python main.py interactive

# Example conversation:
# You: Please check this text: "We shouldn't use contractions in docs."
# Assistant: [Provides style and terminology feedback]
```

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `check` | Comprehensive document analysis | `python main.py check doc.txt` |
| `style` | Style guide compliance check | `python main.py style doc.txt` |
| `terminology` | Terminology consistency check | `python main.py terminology doc.txt` |
| `format` | Convert to Confluence markup | `python main.py format doc.txt --toc` |
| `interactive` | Start interactive session | `python main.py interactive` |
| `tools` | List available tools | `python main.py tools` |
| `setup` | Show setup instructions | `python main.py setup` |

## Configuration

### Style Rules (`config/style_rules.json`)

Add or modify style rules:
```json
{
  "rules": [
    {
      "id": "custom_rule",
      "name": "Custom Rule Name", 
      "description": "Description of what this rule checks",
      "pattern": "regex_pattern_here",
      "severity": "warning",
      "suggestion": "What to do instead"
    }
  ]
}
```

### Terminology (`config/terminology.json`)

Add preferred terms:
```json
{
  "preferred_terms": {
    "API": ["interface", "endpoint"],
    "database": ["DB", "data base"]
  },
  "definitions": {
    "API": "Application Programming Interface - description here"
  }
}
```

## Troubleshooting

### Common Issues

**❌ "OpenAI API key is required"**
- Make sure you've set the `OPENAI_API_KEY` environment variable
- Or create a `.env` file with your API key

**❌ "File not found" errors**
- Check that the file path is correct
- Use absolute paths if having issues with relative paths

**❌ "Module not found" errors**
- Make sure you've installed all dependencies: `pip install -r requirements.txt`
- Check that you're in the correct directory

**❌ Rate limit errors**
- You're hitting OpenAI API rate limits
- Wait a few minutes and try again
- Consider upgrading your OpenAI plan

### Getting Help

1. Run `python main.py setup` for setup guidance
2. Run `python main.py tools` to see available tools
3. Check the sample document in `samples/sample_document.txt`
4. Try interactive mode: `python main.py interactive`

## Performance Tips

- **Use specific commands** (`style`, `terminology`) for faster results when you only need one type of check
- **Batch similar documents** to avoid repeated API calls
- **Use interactive mode** for iterative improvements
- **Save outputs** to files for documentation and sharing