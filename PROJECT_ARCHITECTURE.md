# 🏗️ Technical Writing Assistant - Project Architecture

## 🎯 Project Overview

The Technical Writing Assistant is a modular Python application that combines rule-based text analysis with optional AI-powered insights to improve technical documentation quality.

## 🏛️ Architecture Principles

### 1. **Modular Design**
- Each tool (`style_checker`, `terminology_checker`, `confluence_formatter`) works independently
- Tools can be used standalone or orchestrated by the AI agent
- Easy to add new tools without modifying existing code

### 2. **Configuration-Driven**
- Style rules and terminology preferences defined in JSON files
- No hard-coded business logic - everything is configurable
- Easy to customize for different organizations or projects

### 3. **Layered Approach**
```
┌─────────────────────────────────────┐
│         CLI Interface (main.py)     │  ← User interaction layer
├─────────────────────────────────────┤
│      AI Agent (agent.py)            │  ← Orchestration layer (optional)
├─────────────────────────────────────┤
│   Individual Tools (tools/)         │  ← Core functionality layer
├─────────────────────────────────────┤
│   Configuration (config/)           │  ← Business rules layer
└─────────────────────────────────────┘
```

## 📦 Component Breakdown

### 🎮 **CLI Interface (`main.py`)**
**Purpose**: User-friendly command-line interface using Click framework

**Key Features**:
- Multiple command modes (style, terminology, format, check, interactive)
- File I/O handling with proper error management
- Colorized output using colorama
- Help system and usage examples

**Technologies**: 
- `click` for CLI framework
- `colorama` for colored output
- `pathlib` for cross-platform file handling

### 🧠 **AI Agent (`agent.py`)**
**Purpose**: LangChain-based orchestrator that combines tools with AI reasoning

**Key Features**:
- Tool registration and management
- Conversation memory for interactive sessions
- LLM backend abstraction (easily swappable)
- Intelligent tool selection and result synthesis

**Technologies**:
- `langchain` for agent framework
- `langchain-openai` for GPT integration
- `langchain-community` for additional tools
- Memory management for context retention

### 🔧 **Core Tools (`tools/`)**

#### **Style Checker (`style_checker.py`)**
**Algorithm**:
1. Load rules from JSON configuration
2. Apply regex patterns for rule matching
3. Implement custom logic for complex rules (sentence length)
4. Generate structured issue reports with severity levels

**Pattern Examples**:
```python
# Passive voice detection
r'\b(was|were|is|are|been|being)\s+\w+ed\b'

# Contractions detection  
r"\b\w+'(t|re|ll|ve|d)\b"

# First person pronouns
r'\b(I|we|us|our|my|mine)\b'
```

#### **Terminology Checker (`terminology_checker.py`)**
**Algorithm**:
1. Build reverse mapping from alternatives to preferred terms
2. Tokenize text and match against alternative terms
3. Generate context windows around matches
4. Provide usage statistics and consistency metrics

**Data Structures**:
```python
{
    "preferred_terms": {
        "API": ["interface", "endpoint"]
    },
    "alternative_to_preferred": {
        "interface": "API",
        "endpoint": "API"
    }
}
```

#### **Confluence Formatter (`confluence_formatter.py`)**
**Algorithm**:
1. Line-by-line parsing with state management
2. Pattern-based transformations for inline elements
3. Block-level element detection and conversion
4. Macro insertion for Confluence-specific features

**Transformation Rules**:
```python
# Headers: # Title → h1. Title
(r'^#{1}\s+(.+)$', r'h1. \1')

# Bold: **text** → *text*  
(r'\*\*(.+?)\*\*', r'*\1*')

# Links: [text](url) → [text|url]
(r'\[([^\]]+)\]\(([^)]+)\)', r'[\1|\2]')
```

### ⚙️ **Configuration System (`config/`)**

#### **Style Rules (`style_rules.json`)**
**Schema**:
```json
{
  "rules": [
    {
      "id": "unique_identifier",
      "name": "Human-readable name",
      "description": "What this rule checks",
      "pattern": "regex_pattern",
      "severity": "error|warning",
      "suggestion": "How to fix it"
    }
  ]
}
```

#### **Terminology (`terminology.json`)**
**Schema**:
```json
{
  "preferred_terms": {
    "PreferredTerm": ["alternative1", "alternative2"]
  },
  "definitions": {
    "PreferredTerm": "Explanation of the term"
  }
}
```

## 🔄 Data Flow

### Individual Tool Usage
```
User Input → CLI → Tool → Configuration → Analysis → Formatted Output
```

### AI-Orchestrated Usage
```
User Input → CLI → Agent → LLM → Tool Selection → Tools → Results → LLM → Synthesis → Output
```

### Interactive Mode
```
User → Agent → LLM ↔ Tools ↔ Memory → Response → User
     ↑___________________________________|
```

## 🛠️ Technology Stack

### Core Dependencies
- **Python 3.8+**: Base runtime
- **Click 8.1+**: CLI framework
- **Pydantic 2.5+**: Data validation and settings
- **Colorama 0.4+**: Cross-platform colored output

### AI Dependencies (Optional)
- **LangChain 0.1+**: Agent framework
- **OpenAI API**: Large language model access
- **LangSmith**: Tracing and debugging

### Development Tools
- **JSON**: Configuration format
- **Regex**: Pattern matching engine
- **Virtual Environment**: Dependency isolation

## 🔒 Security Considerations

### API Key Management
- Environment variable storage (`.env` file)
- No hardcoded secrets in source code
- Clear separation between required and optional features

### Input Validation
- File existence checks before processing
- Encoding handling for international text
- Graceful error handling for malformed inputs

### Output Sanitization
- No code execution in user content
- Safe regex pattern compilation
- Controlled file output locations

## 🎯 Performance Characteristics

### Scalability
- **Small files (< 1KB)**: Near-instantaneous processing
- **Medium files (1-100KB)**: Sub-second processing
- **Large files (> 100KB)**: Seconds, may benefit from chunking

### Memory Usage
- **Rule-based tools**: Minimal memory footprint
- **AI features**: Depends on LLM context window
- **Virtual environment**: ~200MB disk space

### Network Dependencies
- **Core tools**: Work completely offline
- **AI features**: Require internet for OpenAI API calls
- **Installation**: One-time download of dependencies

## 🔧 Extension Points

### Adding New Tools
1. Create new file in `tools/` directory
2. Implement tool function with standard signature
3. Register in `agent.py` tools list
4. Add CLI command in `main.py` (optional)

### Custom Rule Types
1. Add new rule schema to `style_rules.json`
2. Implement handler in `StyleChecker._check_rule()`
3. Add corresponding `_check_custom_rule()` method

### Alternative LLM Backends
1. Implement custom LLM class inheriting from LangChain base
2. Modify `agent.py` to use custom LLM
3. Update configuration to include new API settings

## 📊 Testing Strategy

### Unit Tests
- Individual tool functionality
- Configuration parsing
- Pattern matching accuracy

### Integration Tests
- CLI command execution
- File I/O operations
- End-to-end workflows

### Test Data
- `samples/sample_document.txt`: Known issues for regression testing
- Synthetic test cases for edge conditions
- Real-world document samples

## 🚀 Deployment Options

### Local Development
- Virtual environment with pip dependencies
- Direct Python execution
- Configuration in local files

### CI/CD Integration
- Docker container with pre-installed dependencies
- Batch processing capabilities
- Automated report generation

### Team Distribution
- Shared configuration files in version control
- Standardized virtual environment setup
- Documentation templates and examples

## 🔮 Future Architecture Considerations

### Microservices Approach
- Separate services for each tool type
- REST API for tool orchestration
- Centralized configuration management

### Plugin System
- Dynamic tool loading
- Third-party tool integration
- Marketplace for custom rules and tools

### Web Interface
- Browser-based document editing
- Real-time analysis feedback
- Team collaboration features

---

This architecture provides a solid foundation for technical writing assistance while remaining flexible enough to adapt to various organizational needs and future enhancements.