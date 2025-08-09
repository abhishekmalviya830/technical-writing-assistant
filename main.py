#!/usr/bin/env python3
"""
Technical Writing Assistant - CLI Interface

Command-line interface for the Technical Writing Assistant.
Provides easy access to all writing assistance features.
"""

import click
import sys
from pathlib import Path
from typing import Optional

from agent import create_assistant, TechnicalWritingAssistant
from tools.style_checker import check_style_compliance
from tools.terminology_checker import check_terminology_consistency
from tools.confluence_formatter import format_for_confluence


def load_text_file(file_path: str) -> str:
    """Load text from a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        click.echo(f"❌ Error: File '{file_path}' not found.", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error reading file: {e}", err=True)
        sys.exit(1)


def save_text_file(content: str, file_path: str):
    """Save text to a file"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        click.echo(f"✅ Output saved to '{file_path}'")
    except Exception as e:
        click.echo(f"❌ Error saving file: {e}", err=True)
        sys.exit(1)


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """
    🤖 Technical Writing Assistant
    
    An AI-powered tool to improve your technical documentation.
    Check style compliance, ensure terminology consistency, and format for Confluence.
    """
    pass


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Output file path')
@click.option('--no-style', is_flag=True, help='Skip style checking')
@click.option('--no-terminology', is_flag=True, help='Skip terminology checking')
@click.option('--confluence', is_flag=True, help='Format for Confluence')
@click.option('--model', default='gpt-3.5-turbo', help='LLM model to use')
def check(input_file: str, output: Optional[str], no_style: bool, 
          no_terminology: bool, confluence: bool, model: str):
    """
    Check a document for style and terminology issues.
    
    INPUT_FILE: Path to the text file to check
    """
    click.echo("🤖 Technical Writing Assistant - Document Check")
    click.echo("=" * 50)
    
    # Load the document
    click.echo(f"📖 Loading document: {input_file}")
    text = load_text_file(input_file)
    
    try:
        # Create assistant
        assistant = create_assistant(model=model)
        
        # Perform checks
        click.echo("🔍 Analyzing document...")
        result = assistant.check_document(
            text=text,
            check_style=not no_style,
            check_terminology=not no_terminology,
            format_confluence=confluence
        )
        
        # Display results
        click.echo("\n📋 Analysis Results:")
        click.echo("=" * 50)
        click.echo(result)
        
        # Save output if requested
        if output:
            save_text_file(result, output)
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        click.echo("💡 Make sure your OPENAI_API_KEY environment variable is set.", err=True)
        sys.exit(1)


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Output file path')
@click.option('--toc', is_flag=True, help='Add table of contents')
@click.option('--macros', is_flag=True, default=True, help='Convert macro annotations')
def format(input_file: str, output: Optional[str], toc: bool, macros: bool):
    """
    Format a document for Confluence wiki markup.
    
    INPUT_FILE: Path to the text file to format
    """
    click.echo("🤖 Technical Writing Assistant - Confluence Formatter")
    click.echo("=" * 50)
    
    # Load the document
    click.echo(f"📖 Loading document: {input_file}")
    text = load_text_file(input_file)
    
    # Format for Confluence
    click.echo("🔄 Converting to Confluence markup...")
    formatted_text = format_for_confluence(text, add_toc=toc, add_macros=macros)
    
    # Display results
    click.echo("\n📝 Confluence Formatted Text:")
    click.echo("=" * 50)
    click.echo(formatted_text)
    
    # Save output if requested
    if output:
        save_text_file(formatted_text, output)


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Output file path')
def style(input_file: str, output: Optional[str]):
    """
    Check a document for style guide compliance only.
    
    INPUT_FILE: Path to the text file to check
    """
    click.echo("🤖 Technical Writing Assistant - Style Check")
    click.echo("=" * 50)
    
    # Load and check the document
    click.echo(f"📖 Loading document: {input_file}")
    text = load_text_file(input_file)
    
    click.echo("🔍 Checking style compliance...")
    result = check_style_compliance(text)
    
    # Display results
    click.echo("\n📋 Style Check Results:")
    click.echo("=" * 30)
    click.echo(result)
    
    # Save output if requested
    if output:
        save_text_file(result, output)


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', help='Output file path')
def terminology(input_file: str, output: Optional[str]):
    """
    Check a document for terminology consistency only.
    
    INPUT_FILE: Path to the text file to check
    """
    click.echo("🤖 Technical Writing Assistant - Terminology Check")
    click.echo("=" * 50)
    
    # Load and check the document
    click.echo(f"📖 Loading document: {input_file}")
    text = load_text_file(input_file)
    
    click.echo("🔍 Checking terminology consistency...")
    result = check_terminology_consistency(text)
    
    # Display results
    click.echo("\n📋 Terminology Check Results:")
    click.echo("=" * 35)
    click.echo(result)
    
    # Save output if requested
    if output:
        save_text_file(result, output)


@cli.command()
@click.option('--model', default='gpt-3.5-turbo', help='LLM model to use')
def interactive(model: str):
    """
    Start an interactive session with the writing assistant.
    """
    try:
        assistant = create_assistant(model=model)
        assistant.interactive_session()
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        click.echo("💡 Make sure your OPENAI_API_KEY environment variable is set.", err=True)
        sys.exit(1)


@cli.command()
def tools():
    """
    List all available tools and their descriptions.
    """
    click.echo("🛠️  Available Tools:")
    click.echo("=" * 30)
    
    try:
        assistant = create_assistant()
        descriptions = assistant.get_tool_descriptions()
        
        for tool_name, description in descriptions.items():
            click.echo(f"\n🔧 {tool_name}:")
            click.echo(f"   {description}")
            
    except Exception as e:
        click.echo(f"❌ Error: {e}", err=True)
        sys.exit(1)


@cli.command()
def setup():
    """
    Setup guide for first-time users.
    """
    click.echo("🚀 Technical Writing Assistant Setup")
    click.echo("=" * 40)
    
    click.echo("\n1. Install dependencies:")
    click.echo("   pip install -r requirements.txt")
    
    click.echo("\n2. Set up your OpenAI API key:")
    click.echo("   export OPENAI_API_KEY='your-api-key-here'")
    click.echo("   # Or create a .env file with OPENAI_API_KEY=your-api-key-here")
    
    click.echo("\n3. Test the installation:")
    click.echo("   python main.py tools")
    
    click.echo("\n4. Try an example:")
    click.echo("   echo 'This is a test document.' > test.txt")
    click.echo("   python main.py check test.txt")
    
    click.echo("\n5. Start interactive mode:")
    click.echo("   python main.py interactive")
    
    click.echo("\n✅ You're ready to go! Happy writing!")


if __name__ == '__main__':
    cli()