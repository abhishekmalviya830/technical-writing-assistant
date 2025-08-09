# 🚀 Technical Writing Assistant - Quick Reference

## ⚡ Essential Commands

```bash
# Setup (do once)
cd /path/to/technical-writing-assistant
source venv/bin/activate

# Core tools (no API key needed)
python main.py style document.txt          # Find style issues
python main.py terminology document.txt    # Check term consistency  
python main.py format document.txt --toc   # Convert to Confluence

# AI features (needs OpenAI key)
python main.py check document.txt          # Full analysis
python main.py interactive                 # Chat mode

# Utilities
python main.py --help                      # All commands
python test_installation.py               # Test everything works
```

## 📁 Key Files to Know

| File | What It Does |
|------|--------------|
| `main.py` | Your main interface - run this |
| `config/style_rules.json` | Define what style issues to check |
| `config/terminology.json` | Set your preferred technical terms |
| `samples/sample_document.txt` | Test document with intentional issues |
| `.env` | Your OpenAI API key (for AI features) |

## 🎯 What Each Tool Finds

### Style Checker
- ❌ **Contractions**: "don't" → "do not"
- ⚠️ **Passive Voice**: "was written" → "John wrote"  
- ⚠️ **Long Sentences**: 25+ words → break into shorter ones
- ⚠️ **First Person**: "we" → "the team"

### Terminology Checker
- 📝 **Inconsistent Terms**: "interface" → use "API" consistently
- 📊 **Usage Stats**: Shows consistency percentages
- 📖 **Definitions**: Explains what terms mean

### Confluence Formatter
- `# Header` → `h1. Header`
- `**bold**` → `*bold*`
- `[link](url)` → `[link|url]`
- `[INFO: text]` → `{info}text{info}`

## 🛠️ Quick Customization

### Add Style Rule
Edit `config/style_rules.json`:
```json
{
  "id": "my_rule",
  "name": "Rule Name",
  "pattern": "regex_pattern",
  "severity": "warning",
  "suggestion": "What to do instead"
}
```

### Add Company Terms
Edit `config/terminology.json`:
```json
{
  "preferred_terms": {
    "YourTerm": ["alternative1", "alternative2"]
  },
  "definitions": {
    "YourTerm": "What it means"
  }
}
```

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Command not found" | `cd /path/to/project` |
| "ModuleNotFoundError" | `source venv/bin/activate` |
| "No such file" | Check you're in the right directory with `pwd` |
| AI features don't work | Edit `.env` with your OpenAI API key |

## 📊 Expected Results

### Sample Document Test
```bash
python main.py style samples/sample_document.txt
# Should find: 16+ issues (contractions, passive voice, etc.)

python main.py terminology samples/sample_document.txt  
# Should find: 8+ issues ("interface"→"API", "auth"→"authentication")
```

## 💡 Pro Tips

- **Always activate environment first**: `source venv/bin/activate`
- **Test with sample first**: Verify everything works
- **Start with individual tools**: Before using AI features
- **Customize config files**: Add your company's terms and rules
- **Use `--output file.txt`**: Save results to files

## 🔗 More Help

- **📘 [Complete User Guide](COMPLETE_USER_GUIDE.md)** - Full documentation
- **🛠️ [Installation Guide](INSTALLATION.md)** - Setup help
- **🔮 [Future Enhancements](FUTURE_ENHANCEMENTS.md)** - Advanced features

---

**Quick Test**: `python main.py style samples/sample_document.txt` - should show style issues found! 🎉