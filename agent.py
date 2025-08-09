"""
Technical Writing Assistant Agent

This is the main LangChain agent that orchestrates all the writing tools.
It can check style compliance, terminology consistency, and format for Confluence.
"""

import os
from typing import List, Optional
from dotenv import load_dotenv

from langchain.agents import initialize_agent, AgentType, Tool
from langchain.memory import ConversationBufferMemory
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage

# Import our custom tools
from tools.style_checker import check_style_compliance
from tools.terminology_checker import check_terminology_consistency, get_terminology_summary
from tools.confluence_formatter import format_for_confluence, suggest_confluence_improvements


class TechnicalWritingAssistant:
    """Main agent class that coordinates all writing assistance tools"""
    
    def __init__(self, api_key: str = None, model: str = "gpt-3.5-turbo", temperature: float = 0.1):
        """
        Initialize the Technical Writing Assistant
        
        Args:
            api_key: OpenAI API key (if None, will load from environment)
            model: LLM model to use
            temperature: LLM temperature setting (lower = more consistent)
        """
        # Load environment variables
        load_dotenv()
        
        # Set up API key
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
        elif not os.environ.get("OPENAI_API_KEY"):
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature
        )
        
        # Initialize memory for conversation context
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        
        # Define tools available to the agent
        self.tools = [
            Tool(
                name="style_checker",
                description="Check text against style guide rules. Use this to find passive voice, contractions, long sentences, and other style issues. Input should be the text to check.",
                func=check_style_compliance
            ),
            Tool(
                name="terminology_checker",
                description="Check text for terminology consistency issues. Use this to find inconsistent use of technical terms. Input should be the text to check.",
                func=check_terminology_consistency
            ),
            Tool(
                name="terminology_summary",
                description="Get a summary of terminology usage in text. Use this to see how consistently terms are used. Input should be the text to analyze.",
                func=get_terminology_summary
            ),
            Tool(
                name="confluence_formatter",
                description="Convert text to Confluence wiki markup format. Use this to format text for Confluence. Input should be the text to format.",
                func=lambda text: format_for_confluence(text, add_toc=True, add_macros=True)
            ),
            Tool(
                name="confluence_suggestions",
                description="Get suggestions for improving Confluence formatting. Use this to get tips for better Confluence markup. Input should be the text to analyze.",
                func=suggest_confluence_improvements
            )
        ]
        
        # System message that defines the agent's role and behavior
        self.system_message = """You are a Technical Writing Assistant, an expert in creating clear, consistent, and well-formatted technical documentation.

Your role is to help users improve their technical writing by:
1. Checking compliance with style guide rules (avoiding passive voice, contractions, etc.)
2. Ensuring terminology consistency throughout documents
3. Formatting text for Confluence wiki markup
4. Providing actionable suggestions for improvement

When a user provides text, you should:
- Always check for style issues using the style_checker tool
- Check for terminology consistency using the terminology_checker tool
- If requested, format the text for Confluence using the confluence_formatter tool
- Provide clear, actionable feedback with specific examples
- Explain why certain changes are recommended

Be helpful, professional, and focus on making the writing clearer and more consistent.
If the user asks for a specific type of check only, focus on that. Otherwise, provide a comprehensive review."""
        
        # Initialize the agent
        self.agent = initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
            memory=self.memory,
            verbose=True,
            system_message=self.system_message
        )
    
    def check_document(self, text: str, check_style: bool = True, 
                      check_terminology: bool = True, format_confluence: bool = False) -> str:
        """
        Perform a comprehensive check of a document
        
        Args:
            text: The text to check
            check_style: Whether to check style compliance
            check_terminology: Whether to check terminology consistency
            format_confluence: Whether to format for Confluence
            
        Returns:
            A comprehensive report with all requested checks
        """
        prompt = f"Please review this technical document:\n\n{text}\n\n"
        
        if check_style and check_terminology and format_confluence:
            prompt += "Please check for style issues, terminology consistency, and format it for Confluence."
        elif check_style and check_terminology:
            prompt += "Please check for style issues and terminology consistency."
        elif check_style:
            prompt += "Please check for style guide compliance issues."
        elif check_terminology:
            prompt += "Please check for terminology consistency issues."
        elif format_confluence:
            prompt += "Please format this text for Confluence wiki markup."
        else:
            prompt += "Please provide a general review of this document."
        
        return self.agent.run(prompt)
    
    def format_for_confluence(self, text: str) -> str:
        """Format text specifically for Confluence"""
        prompt = f"Please format this text for Confluence wiki markup:\n\n{text}"
        return self.agent.run(prompt)
    
    def interactive_session(self):
        """Start an interactive session with the assistant"""
        print("🤖 Technical Writing Assistant")
        print("=" * 50)
        print("I'm here to help improve your technical writing!")
        print("You can ask me to:")
        print("- Check style compliance")
        print("- Check terminology consistency") 
        print("- Format text for Confluence")
        print("- Review documents comprehensively")
        print("\nType 'quit' to exit.\n")
        
        while True:
            try:
                user_input = input("\n💬 You: ")
                
                if user_input.lower() in ['quit', 'exit', 'bye']:
                    print("\n👋 Goodbye! Happy writing!")
                    break
                
                if not user_input.strip():
                    print("Please enter some text or a question.")
                    continue
                
                print("\n🤖 Assistant:")
                response = self.agent.run(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Happy writing!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                print("Please try again or type 'quit' to exit.")
    
    def get_available_tools(self) -> List[str]:
        """Get list of available tools"""
        return [tool.name for tool in self.tools]
    
    def get_tool_descriptions(self) -> dict:
        """Get descriptions of all available tools"""
        return {tool.name: tool.description for tool in self.tools}


# Factory function for easy initialization
def create_assistant(api_key: str = None, model: str = "gpt-3.5-turbo") -> TechnicalWritingAssistant:
    """
    Create a Technical Writing Assistant instance
    
    Args:
        api_key: OpenAI API key (optional if set in environment)
        model: LLM model to use
        
    Returns:
        Initialized TechnicalWritingAssistant instance
    """
    return TechnicalWritingAssistant(api_key=api_key, model=model)


if __name__ == "__main__":
    # Test the agent
    try:
        assistant = create_assistant()
        
        # Test document
        test_doc = """
        # User Authentication Guide
        
        This guide explains how we authenticate users in our system.
        
        The API interface was designed by our team to handle user login.
        We're using JWT tokens for session management.
        Don't forget to validate tokens on each request.
        
        The config contains the following settings:
        - Token expiration time
        - Secret key for signing
        """
        
        print("Testing comprehensive document check:")
        result = assistant.check_document(test_doc, 
                                        check_style=True, 
                                        check_terminology=True, 
                                        format_confluence=True)
        print(result)
        
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to set your OPENAI_API_KEY environment variable.")