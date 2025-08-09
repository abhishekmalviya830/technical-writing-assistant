#!/bin/bash

echo "🤖 Technical Writing Assistant - Automated Setup"
echo "================================================"

# Navigate to the correct directory
cd /Users/abhishek.malviya/Documents/FinanceTrackerApplication/backend/finance-tracker/technical-writing-assistant

echo "📁 Current directory: $(pwd)"

echo ""
echo "📦 Installing Python dependencies..."
echo "===================================="

# Install dependencies
pip3 install langchain==0.1.0 langchain-openai==0.0.5 langchain-community==0.0.10 python-dotenv==1.0.0 click==8.1.7 colorama==0.4.6 pydantic==2.5.0

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
else
    echo "❌ Failed to install dependencies. Trying alternative method..."
    python3 -m pip install langchain==0.1.0 langchain-openai==0.0.5 langchain-community==0.0.10 python-dotenv==1.0.0 click==8.1.7 colorama==0.4.6 pydantic==2.5.0
fi

echo ""
echo "🔑 Setting up environment file..."
echo "================================"

# Create .env file template
cat > .env << EOF
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Replace 'your_openai_api_key_here' with your actual OpenAI API key
# You can get one from: https://platform.openai.com/api-keys

# Optional: Custom LLM API Configuration (for future use)
# CUSTOM_LLM_API_URL=http://localhost:8000/v1/chat/completions
# CUSTOM_LLM_API_KEY=your_custom_api_key
EOF

echo "✅ Created .env file template"
echo "⚠️  IMPORTANT: Edit the .env file and add your OpenAI API key!"

echo ""
echo "🧪 Running installation test..."
echo "=============================="

# Run the test script
python3 test_installation.py

echo ""
echo "🎉 Setup Complete!"
echo "=================="
echo ""
echo "Next steps:"
echo "1. Edit the .env file and add your OpenAI API key"
echo "2. Test the assistant:"
echo "   python3 main.py check samples/sample_document.txt"
echo "3. Try interactive mode:"
echo "   python3 main.py interactive"
echo "4. See all commands:"
echo "   python3 main.py --help"
echo ""
echo "🚀 Your Technical Writing Assistant is ready to use!"