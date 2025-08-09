# Future Enhancement Guide

This document explains how to extend and modify the Technical Writing Assistant.

## Swapping the LLM Backend

### Option 1: Use a Different OpenAI Model

Simply change the model parameter:

```python
# In agent.py or when creating the assistant
assistant = create_assistant(model="gpt-4")  # or "gpt-3.5-turbo-16k"
```

### Option 2: Use a Custom LLM API

Modify the `agent.py` file to use a custom LLM endpoint:

```python
# Add this to agent.py imports
from langchain.llms.base import LLM
from langchain.callbacks.manager import CallbackManagerForLLMRun
import requests

class CustomLLM(LLM):
    """Custom LLM that connects to your internal API"""
    
    api_url: str
    api_key: str = None
    
    @property
    def _llm_type(self) -> str:
        return "custom"
    
    def _call(self, prompt: str, stop=None, run_manager=None) -> str:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        
        data = {
            "prompt": prompt,
            "max_tokens": 1000,
            "temperature": 0.1
        }
        
        response = requests.post(self.api_url, json=data, headers=headers)
        return response.json()["choices"][0]["text"]

# Then in TechnicalWritingAssistant.__init__():
if custom_llm_url:
    self.llm = CustomLLM(api_url=custom_llm_url, api_key=custom_api_key)
else:
    self.llm = ChatOpenAI(model=model, temperature=temperature)
```

### Option 3: Use Hugging Face Models

```python
# Add to requirements.txt:
# transformers>=4.21.0
# torch>=1.12.0

# In agent.py:
from langchain.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline

def create_local_llm():
    model_name = "microsoft/DialoGPT-medium"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    
    pipe = pipeline(
        "text-generation",
        model=model,
        tokenizer=tokenizer,
        max_length=512
    )
    
    return HuggingFacePipeline(pipeline=pipe)
```

## Adding a Web UI

### Option 1: Streamlit Interface

Create `streamlit_app.py`:

```python
import streamlit as st
from agent import create_assistant

st.title("🤖 Technical Writing Assistant")

# Initialize session state
if 'assistant' not in st.session_state:
    try:
        st.session_state.assistant = create_assistant()
    except Exception as e:
        st.error(f"Error initializing assistant: {e}")
        st.stop()

# File upload
uploaded_file = st.file_uploader("Upload a document", type=['txt', 'md'])

if uploaded_file:
    content = uploaded_file.read().decode('utf-8')
    st.text_area("Document Content", content, height=200)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Check Style"):
            with st.spinner("Checking style..."):
                result = st.session_state.assistant.check_document(
                    content, check_style=True, check_terminology=False
                )
                st.write(result)
    
    with col2:
        if st.button("Check Terminology"):
            with st.spinner("Checking terminology..."):
                result = st.session_state.assistant.check_document(
                    content, check_style=False, check_terminology=True
                )
                st.write(result)
    
    with col3:
        if st.button("Format for Confluence"):
            with st.spinner("Formatting..."):
                result = st.session_state.assistant.format_for_confluence(content)
                st.code(result, language='wiki')

# Interactive chat
st.subheader("Chat with Assistant")
user_input = st.text_input("Ask a question or paste text to review:")

if user_input:
    with st.spinner("Thinking..."):
        response = st.session_state.assistant.agent.run(user_input)
        st.write(response)
```

Run with: `streamlit run streamlit_app.py`

### Option 2: FastAPI Backend + HTML Frontend

Create `fastapi_app.py`:

```python
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from agent import create_assistant

app = FastAPI(title="Technical Writing Assistant API")

# Initialize assistant
try:
    assistant = create_assistant()
except Exception as e:
    print(f"Error initializing assistant: {e}")
    assistant = None

class DocumentRequest(BaseModel):
    text: str
    check_style: bool = True
    check_terminology: bool = True
    format_confluence: bool = False

@app.post("/api/check")
async def check_document(request: DocumentRequest):
    if not assistant:
        raise HTTPException(status_code=500, detail="Assistant not initialized")
    
    try:
        result = assistant.check_document(
            text=request.text,
            check_style=request.check_style,
            check_terminology=request.check_terminology,
            format_confluence=request.format_confluence
        )
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat")
async def chat(request: dict):
    if not assistant:
        raise HTTPException(status_code=500, detail="Assistant not initialized")
    
    try:
        response = assistant.agent.run(request["message"])
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve static files
app.mount("/", StaticFiles(directory="static", html=True), name="static")
```

Create `static/index.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>Technical Writing Assistant</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; }
        .container { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
        textarea { width: 100%; height: 300px; }
        button { background: #007cba; color: white; border: none; padding: 10px 20px; margin: 5px; }
        .result { background: #f5f5f5; padding: 15px; border-radius: 5px; white-space: pre-wrap; }
    </style>
</head>
<body>
    <h1>🤖 Technical Writing Assistant</h1>
    
    <div class="container">
        <div>
            <h3>Document Input</h3>
            <textarea id="document" placeholder="Paste your document here..."></textarea>
            <br>
            <button onclick="checkDocument('style')">Check Style</button>
            <button onclick="checkDocument('terminology')">Check Terminology</button>
            <button onclick="checkDocument('all')">Full Check</button>
            <button onclick="formatConfluence()">Format for Confluence</button>
        </div>
        
        <div>
            <h3>Results</h3>
            <div id="results" class="result">Results will appear here...</div>
        </div>
    </div>
    
    <script>
        async function checkDocument(type) {
            const text = document.getElementById('document').value;
            const request = {
                text: text,
                check_style: type === 'style' || type === 'all',
                check_terminology: type === 'terminology' || type === 'all',
                format_confluence: false
            };
            
            const response = await fetch('/api/check', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(request)
            });
            
            const data = await response.json();
            document.getElementById('results').textContent = data.result;
        }
        
        async function formatConfluence() {
            const text = document.getElementById('document').value;
            const request = {
                text: text,
                check_style: false,
                check_terminology: false,
                format_confluence: true
            };
            
            const response = await fetch('/api/check', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(request)
            });
            
            const data = await response.json();
            document.getElementById('results').textContent = data.result;
        }
    </script>
</body>
</html>
```

Run with: `uvicorn fastapi_app:app --reload`

## Adding New Tools

### Step 1: Create the Tool Function

Create a new file `tools/my_new_tool.py`:

```python
def my_new_check(text: str) -> str:
    """
    My custom writing check.
    
    Args:
        text: The text to analyze
        
    Returns:
        Analysis results
    """
    # Your custom logic here
    issues = []
    
    # Example: Check for too many exclamation points
    exclamation_count = text.count('!')
    if exclamation_count > 3:
        issues.append(f"Too many exclamation points: {exclamation_count}")
    
    if issues:
        return "Issues found:\n" + "\n".join(f"• {issue}" for issue in issues)
    else:
        return "✅ No issues found!"
```

### Step 2: Add to Agent

In `agent.py`, add your tool to the tools list:

```python
# Import your tool
from tools.my_new_tool import my_new_check

# Add to the tools list in TechnicalWritingAssistant.__init__
Tool(
    name="my_new_tool",
    description="Description of what your tool does. Input should be the text to check.",
    func=my_new_check
)
```

### Step 3: Add CLI Command (Optional)

In `main.py`, add a new command:

```python
@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
def mynewcheck(input_file: str):
    """Run my custom check on a document."""
    text = load_text_file(input_file)
    result = my_new_check(text)
    click.echo(result)
```

## Customizing Style Rules

### Adding New Pattern-Based Rules

Edit `config/style_rules.json`:

```json
{
  "rules": [
    {
      "id": "avoid_very",
      "name": "Avoid 'Very'",
      "description": "The word 'very' is often unnecessary",
      "pattern": "\\bvery\\s+\\w+",
      "severity": "warning",
      "suggestion": "Consider using a stronger adjective instead"
    }
  ]
}
```

### Adding Custom Rule Logic

In `tools/style_checker.py`, add a new rule type:

```python
def _check_rule(self, text: str, rule: Dict[str, Any]) -> List[StyleIssue]:
    """Check text against a specific rule"""
    issues = []
    
    if rule['id'] == 'sentence_length':
        issues.extend(self._check_sentence_length(text, rule))
    elif rule['id'] == 'my_custom_rule':
        issues.extend(self._check_my_custom_rule(text, rule))
    else:
        # Pattern-based rules
        if 'pattern' in rule:
            issues.extend(self._check_pattern(text, rule))
    
    return issues

def _check_my_custom_rule(self, text: str, rule: Dict[str, Any]) -> List[StyleIssue]:
    """Custom rule implementation"""
    issues = []
    # Your custom logic here
    return issues
```

## Performance Optimization

### Caching Results

```python
from functools import lru_cache
import hashlib

@lru_cache(maxsize=100)
def cached_style_check(text_hash: str, text: str) -> str:
    return check_style_compliance(text)

def check_with_cache(text: str) -> str:
    text_hash = hashlib.md5(text.encode()).hexdigest()
    return cached_style_check(text_hash, text)
```

### Async Processing

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

async def check_document_async(text: str) -> dict:
    """Run all checks in parallel"""
    with ThreadPoolExecutor() as executor:
        loop = asyncio.get_event_loop()
        
        # Run checks in parallel
        style_task = loop.run_in_executor(executor, check_style_compliance, text)
        terminology_task = loop.run_in_executor(executor, check_terminology_consistency, text)
        
        # Wait for all tasks to complete
        style_result = await style_task
        terminology_result = await terminology_task
        
        return {
            'style': style_result,
            'terminology': terminology_result
        }
```

This guide should help you extend and customize the Technical Writing Assistant for your specific needs!