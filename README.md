# 🤖 Technical Writing Assistant

> An AI-powered tool that helps you write better technical documentation by checking style, ensuring terminology consistency, and formatting for Confluence.

## ✨ What Does It Do?

- **🔍 Finds Writing Issues** - Detects passive voice, contractions, long sentences, and inconsistent terminology
- **📚 Ensures Consistency** - Makes sure you use the same technical terms throughout your documents  
- **🌐 Formats for Confluence** - Converts your text to proper Confluence wiki markup
- **🤖 Provides Smart Suggestions** - Uses AI to explain why changes are needed

## 🚀 Quick Start (2 Minutes)

```bash
# 1. Navigate to the project
cd technical-writing-assistant

# 2. Activate environment
source venv/bin/activate

# 3. Test it works
python main.py style samples/sample_document.txt
```

**That's it!** You should see a report with style issues found.

## 📋 Available Commands

```bash
# Individual tools (work offline, no API key needed)
python main.py style document.txt          # Check writing style
python main.py terminology document.txt    # Check term consistency
python main.py format document.txt --toc   # Convert to Confluence

# AI-powered features (requires OpenAI API key)
python main.py check document.txt          # Comprehensive analysis
python main.py interactive                 # Chat with the assistant

# Utility commands
python main.py --help                      # See all options
python main.py tools                       # List available tools
```

## 🎯 Example Output

**Style Checker:**
```
🚨 ERRORS:
• [ERROR] Avoid Contractions: Use "do not" instead of "don't"

⚠️ WARNINGS:  
• [WARNING] Passive Voice: Consider "John wrote" instead of "was written"
• [WARNING] Long Sentences: Break this 35-word sentence into shorter ones
```

**Terminology Checker:**
```
📝 Use 'API' consistently:
Definition: Application Programming Interface
• Replace 'interface' at position 45
  Context: ...the authentication interface provides access...
```

**Confluence Formatter:**
```
Input:  # Title
        **Bold** text
        
Output: h1. Title
        *Bold* text
```

## 🛠️ Features

| Feature | Description | API Key Required |
|---------|-------------|------------------|
| **Style Checking** | Finds passive voice, contractions, long sentences | ❌ No |
| **Terminology Consistency** | Ensures consistent technical terms | ❌ No |
| **Confluence Formatting** | Converts to wiki markup | ❌ No |
| **AI Analysis** | Intelligent explanations and suggestions | ✅ Yes |
| **Interactive Chat** | Conversational assistance | ✅ Yes |

## 📖 Documentation

- **📘 [Complete User Guide](COMPLETE_USER_GUIDE.md)** - Comprehensive guide for beginners
- **🛠️ [Installation Guide](INSTALLATION.md)** - Setup instructions and troubleshooting
- **🔮 [Future Enhancements](FUTURE_ENHANCEMENTS.md)** - How to extend and customize

## 🎨 Customization

**Add Your Style Rules** (`config/style_rules.json`):
```json
{
  "id": "avoid_very",
  "name": "Avoid 'Very'",
  "pattern": "\\bvery\\s+\\w+",
  "suggestion": "Use a stronger adjective"
}
```

**Add Your Company Terms** (`config/terminology.json`):
```json
{
  "preferred_terms": {
    "API": ["interface", "endpoint"],
    "microservice": ["micro-service", "micro service"]
  }
}
```

## 🧪 Testing

```bash
# Run comprehensive tests
python test_installation.py

# Test with sample document (has intentional issues)
python main.py style samples/sample_document.txt
```

## 🔑 AI Features Setup (Optional)

For the full AI-powered analysis:

1. Get OpenAI API key: https://platform.openai.com/api-keys
2. Edit `.env`: Replace `your_openai_api_key_here` with your key
3. Test: `python main.py check samples/sample_document.txt`

## 💡 Pro Tips

- **Start simple**: Use individual tools first (`style`, `terminology`, `format`)
- **Customize for your team**: Edit the config files with your preferred terms
- **Use with CI/CD**: Add style checks to your documentation pipeline
- **Batch process**: Check multiple files at once

## 🎉 What You Get

✅ **Professional writing assistant** that catches issues before others do  
✅ **Consistent terminology** across all your documentation  
✅ **Perfect Confluence formatting** without manual work  
✅ **Extensible system** you can customize for your needs  
✅ **Works offline** for core features (no internet needed)  

---

**Ready to improve your technical writing?** Start with: `python main.py style samples/sample_document.txt` 🚀