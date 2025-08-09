# 🤖 Technical Writing Assistant - Complete User Guide

## 📖 What is This?

The **Technical Writing Assistant** is an AI-powered tool that helps you write better technical documentation. Think of it as having a professional technical writer sitting next to you, checking your work and making suggestions.

### 🎯 What Does It Do?

1. **Finds Writing Problems** - Spots passive voice, contractions, long sentences, and inconsistent terminology
2. **Ensures Consistency** - Makes sure you use the same technical terms throughout your document
3. **Formats for Confluence** - Converts your text to proper Confluence wiki markup
4. **Provides Smart Suggestions** - Uses AI to explain why changes are needed and how to fix them

### 👥 Who Should Use This?

- **Technical Writers** creating documentation
- **Software Engineers** writing API docs, README files, or technical guides
- **Product Managers** creating specifications and requirements
- **Anyone** who wants to improve their technical writing

---

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- **macOS** (this guide is for Mac users)
- **Python 3.8+** (usually pre-installed on Mac)
- **Internet connection** (for initial setup only)

### Step 1: Open Terminal
1. Press `Cmd + Space` to open Spotlight
2. Type "Terminal" and press Enter
3. A black window will open - this is your terminal

### Step 2: Navigate to the Project
Copy and paste this command into your terminal:
```bash
cd /Users/abhishek.malviya/Documents/FinanceTrackerApplication/backend/finance-tracker/technical-writing-assistant
```

### Step 3: Activate the Environment
```bash
source venv/bin/activate
```
*You should see `(venv)` appear at the beginning of your terminal prompt*

### Step 4: Test It Works
```bash
python main.py style samples/sample_document.txt
```

If you see a report with style issues found, **congratulations! It's working!** 🎉

---

## 📁 Understanding the Project Structure

```
technical-writing-assistant/
├── 🎮 main.py                    # Your main interface - run this file
├── 🧠 agent.py                   # AI coordinator (needs OpenAI key)
├── ⚙️ .env                       # API keys configuration
├── 📋 requirements.txt           # List of needed software
├── 🔧 tools/                    # The actual writing tools
│   ├── ✏️ style_checker.py      # Finds style problems
│   ├── 📖 terminology_checker.py # Checks word consistency
│   └── 🌐 confluence_formatter.py # Converts to Confluence
├── ⚙️ config/                   # Configuration files
│   ├── 📝 style_rules.json      # Defines what to check for
│   └── 📚 terminology.json      # Dictionary of preferred terms
├── 📂 samples/                  # Test documents
│   └── 📄 sample_document.txt   # Example with intentional problems
├── 📖 Documentation files       # Various .md files with instructions
└── 🐍 venv/                     # Python environment (auto-created)
```

### 🎮 **main.py - Your Control Panel**
This is the file you'll run most often. It provides easy commands:

```bash
python main.py style document.txt      # Check writing style
python main.py terminology document.txt # Check word consistency  
python main.py format document.txt     # Convert to Confluence
python main.py check document.txt      # Full AI analysis (needs API key)
python main.py interactive             # Chat with the assistant
python main.py --help                  # See all commands
```

### 🔧 **tools/ - The Writing Experts**

**style_checker.py** - Your Style Police
- Finds passive voice: "The code was written" → "John wrote the code"
- Spots contractions: "don't" → "do not"
- Flags long sentences (over 25 words)
- Identifies first-person pronouns: "we" → "the team"

**terminology_checker.py** - Your Consistency Guardian
- Ensures you use "API" instead of mixing "API" and "interface"
- Provides definitions for technical terms
- Shows usage statistics across your document
- Suggests corrections with context

**confluence_formatter.py** - Your Format Converter
- Converts `# Header` to `h1. Header`
- Changes `**bold**` to `*bold*`
- Transforms tables, lists, and code blocks
- Adds Confluence-specific features like `{info}` panels

### ⚙️ **config/ - Your Rule Books**

**style_rules.json** - Defines What to Check
```json
{
  "rules": [
    {
      "name": "Avoid Contractions",
      "pattern": "\\b\\w+'(t|re|ll|ve|d)\\b",
      "severity": "error",
      "suggestion": "Use full forms in technical writing"
    }
  ]
}
```

**terminology.json** - Your Company Dictionary
```json
{
  "preferred_terms": {
    "API": ["interface", "endpoint"],
    "database": ["DB", "data base"]
  },
  "definitions": {
    "API": "Application Programming Interface - a set of protocols for building software"
  }
}
```

---

## 🛠️ How to Use Each Feature

### 📝 Style Checking

**What it does**: Finds common writing problems that make technical documents hard to read.

**How to use**:
```bash
python main.py style your_document.txt
```

**What you'll see**:
```
🚨 ERRORS:
• [ERROR] Avoid Contractions: Use "do not" instead of "don't"
• [ERROR] Avoid Contractions: Use "we have" instead of "we've"

⚠️ WARNINGS:
• [WARNING] Passive Voice: Consider "John wrote the code" instead of "the code was written"
• [WARNING] Long Sentences: Break this 35-word sentence into shorter ones
• [WARNING] First Person: Use "the team" instead of "we"
```

**What each means**:
- **Contractions**: Technical writing should be formal
- **Passive Voice**: Active voice is clearer ("John did X" vs "X was done by John")
- **Long Sentences**: Shorter sentences are easier to understand
- **First Person**: Technical docs should be objective

### 📚 Terminology Checking

**What it does**: Ensures you use consistent technical terms throughout your document.

**How to use**:
```bash
python main.py terminology your_document.txt
```

**What you'll see**:
```
📝 Use 'API' consistently:
Definition: Application Programming Interface - a set of protocols for building software
• Replace 'interface' at position 45
  Context: ...the authentication interface provides access...
• Replace 'endpoint' at position 120
  Context: ...each endpoint in the system...

📊 Term Usage Summary:
✅ JavaScript: 5 preferred, 0 alternatives (100% consistent)
⚠️ API: 3 preferred, 2 alternatives (60% consistent)
```

### 🌐 Confluence Formatting

**What it does**: Converts your markdown-style text into Confluence wiki markup.

**How to use**:
```bash
python main.py format your_document.txt --toc
```

**Input Example**:
```markdown
# Getting Started
This is **important** information.

## Prerequisites
- Python 3.8+
- Git installed

[INFO: Make sure to backup your data]

| Feature | Status |
|---------|--------|
| Auth | Complete |
```

**Output**:
```confluence
{toc}

h1. Getting Started
This is *important* information.

h2. Prerequisites
* Python 3.8+
* Git installed

{info}
Make sure to backup your data
{info}

||Feature||Status||
|Auth|Complete|
```

### 🤖 Full AI Analysis (Requires OpenAI API Key)

**What it does**: Combines all tools with AI-powered explanations and suggestions.

**Setup required**:
1. Get API key from https://platform.openai.com/api-keys
2. Edit `.env` file: Replace `your_openai_api_key_here` with your actual key
3. Run: `python main.py check your_document.txt`

**What you'll get**: Intelligent analysis that explains not just what's wrong, but why it matters and how to fix it.

---

## 📋 Step-by-Step Testing Guide

### Test 1: Style Checker
```bash
# Make sure you're in the right directory and environment is active
cd /path/to/technical-writing-assistant
source venv/bin/activate

# Test with sample document
python main.py style samples/sample_document.txt

# Expected: Should find 16+ style issues including:
# - Contractions: "shouldn't", "we're", "don't"
# - Passive voice: "was designed", "was implemented"
# - First person: "our", "we"
# - Long sentences
```

### Test 2: Terminology Checker
```bash
python main.py terminology samples/sample_document.txt

# Expected: Should find 8+ terminology issues including:
# - "interface" should be "API"
# - "javascript" should be "JavaScript"
# - "auth" should be "authentication"
# - "config" should be "configuration"
```

### Test 3: Confluence Formatter
```bash
python main.py format samples/sample_document.txt --toc

# Expected: Should convert to Confluence markup with:
# - {toc} at the top
# - h1., h2., h3. headers
# - *bold* text instead of **bold**
# - ||table|| headers
# - {info} panels
```

### Test 4: Create Your Own Test
```bash
# Create a test document with problems
echo "This document was written by our team. We shouldn't use contractions in technical writing. The API interface was designed to handle user authentication." > my_test.txt

# Test it
python main.py style my_test.txt
python main.py terminology my_test.txt

# You should see issues found!
```

---

## 🎨 Customization Guide

### Adding Your Own Style Rules

Edit `config/style_rules.json` to add custom rules:

```json
{
  "rules": [
    {
      "id": "avoid_very",
      "name": "Avoid 'Very'",
      "description": "The word 'very' is often unnecessary",
      "pattern": "\\bvery\\s+\\w+",
      "severity": "warning",
      "suggestion": "Use a stronger adjective instead of 'very + adjective'"
    },
    {
      "id": "avoid_exclamation",
      "name": "Limit Exclamation Points",
      "description": "Technical writing should be professional",
      "pattern": "!{2,}",
      "severity": "error",
      "suggestion": "Use only one exclamation point, or none"
    }
  ]
}
```

### Adding Your Company's Terminology

Edit `config/terminology.json`:

```json
{
  "preferred_terms": {
    "microservice": ["micro-service", "micro service", "microservices"],
    "DevOps": ["devops", "dev-ops", "dev ops"],
    "CI/CD": ["continuous integration", "continuous deployment"],
    "Kubernetes": ["k8s", "kube"]
  },
  "definitions": {
    "microservice": "A software architecture pattern where applications are built as independent, deployable services",
    "DevOps": "Development and Operations - a culture combining software development and IT operations",
    "CI/CD": "Continuous Integration/Continuous Deployment - automated software delivery practices",
    "Kubernetes": "An open-source container orchestration platform"
  }
}
```

---

## 🚨 Troubleshooting Guide

### Problem: "Command not found" or "No such file"
**Solution**: Make sure you're in the right directory
```bash
pwd  # Shows current directory
# Should show: /Users/.../technical-writing-assistant
cd /Users/abhishek.malviya/Documents/FinanceTrackerApplication/backend/finance-tracker/technical-writing-assistant
```

### Problem: "ModuleNotFoundError"
**Solution**: Activate the virtual environment
```bash
source venv/bin/activate
# You should see (venv) at the start of your prompt
```

### Problem: "Permission denied"
**Solution**: Make files executable
```bash
chmod +x main.py
chmod +x setup.sh
```

### Problem: Style/terminology checker shows no issues
**Possible causes**:
1. Your document actually has no issues (great!)
2. Check that config files exist: `ls config/`
3. Test with the sample: `python main.py style samples/sample_document.txt`

### Problem: AI features not working
**Solution**: Check your API key
```bash
cat .env  # Should show your actual API key, not "your_openai_api_key_here"
```

---

## 📊 Understanding the Output

### Style Checker Output Explained
```
Found 5 style issue(s):

🚨 ERRORS:
• [ERROR] Avoid Contractions: Use full forms (e.g., 'do not' instead of 'don't') (found: 'shouldn't')
```
- **🚨 ERRORS**: Must fix these - they violate technical writing standards
- **⚠️ WARNINGS**: Should consider fixing - they make text harder to read
- **Found text**: Shows exactly what was detected
- **Suggestion**: Tells you how to fix it

### Terminology Output Explained
```
📝 Use 'API' consistently:
   Definition: Application Programming Interface - a set of protocols...
   • Replace 'interface' at position 45
     Context: ...the authentication interface provides access...
```
- **📝 Preferred term**: What you should use
- **Definition**: Explanation of the term
- **Position**: Where in the document the issue was found
- **Context**: Surrounding text to help you locate it

### Confluence Output Explained
- **{toc}**: Table of contents macro
- **h1., h2., h3.**: Confluence header syntax
- **||header||**: Confluence table header
- **{info}...{info}**: Information panel
- **[link|url]**: Confluence link format

---

## 🎯 Best Practices

### For Style Checking
1. **Run style check early** in your writing process
2. **Fix errors first**, then warnings
3. **Don't ignore long sentence warnings** - they really do hurt readability
4. **Use active voice** whenever possible

### For Terminology
1. **Build your terminology list** based on your company's standards
2. **Run terminology checks** before publishing documents
3. **Use definitions** to educate your team on proper terms
4. **Be consistent** - pick one term and stick with it

### For Confluence Formatting
1. **Always use --toc** for documents with multiple sections
2. **Preview in Confluence** after conversion to check formatting
3. **Use {info} panels** for important notes
4. **Test links** after conversion

---

## 🔮 Advanced Features

### Interactive Mode
```bash
python main.py interactive
```
This starts a chat session where you can:
- Paste text for immediate analysis
- Ask questions about writing best practices
- Get explanations for why certain rules exist

### Batch Processing
```bash
# Check multiple files
for file in docs/*.txt; do
    python main.py style "$file" --output "${file%.txt}_style_report.txt"
done
```

### Custom Output Formats
```bash
# Save results to file
python main.py style document.txt --output style_report.txt

# Include table of contents in Confluence output
python main.py format document.txt --toc --output confluence_version.txt
```

---

## 🤝 Getting Help

### Built-in Help
```bash
python main.py --help          # See all commands
python main.py style --help    # Help for specific command
python main.py setup           # Setup guidance
```

### Testing Your Installation
```bash
python test_installation.py    # Comprehensive system test
```

### Common Commands Reference
```bash
# Basic usage
python main.py style file.txt
python main.py terminology file.txt
python main.py format file.txt

# With options
python main.py format file.txt --toc --output confluence.txt
python main.py style file.txt --output report.txt

# AI features (needs OpenAI key)
python main.py check file.txt
python main.py interactive
```

---

## 📈 What Success Looks Like

After using this tool regularly, you should see:

1. **Fewer revision cycles** - catch issues before others do
2. **More consistent documentation** - same terms used everywhere
3. **Faster Confluence publishing** - no manual formatting needed
4. **Better readability scores** - shorter sentences, active voice
5. **Team alignment** - everyone uses the same terminology

---

## 🎉 Conclusion

You now have a professional-grade technical writing assistant that can:
- **Automatically find** 16 types of writing issues
- **Ensure consistency** across all your documents
- **Format perfectly** for Confluence
- **Provide intelligent suggestions** (with AI features)
- **Be customized** for your company's needs

**Start with the basics**: Use the style and terminology checkers on your existing documents. You'll be amazed at what you find!

**Remember**: The goal isn't perfect writing on the first try - it's having a reliable system that helps you improve consistently.

Happy writing! 🚀