#!/usr/bin/env python3
"""
Test Installation Script
This script tests the Technical Writing Assistant without external dependencies first,
then guides you through the full installation.
"""

import sys
import os
import subprocess
import re

def test_basic_functionality():
    """Test core functionality without external dependencies"""
    print("🧪 Testing Basic Functionality (No External Dependencies)")
    print("=" * 60)
    
    # Test text for analysis
    test_text = """
    This document was written by our team. We shouldn't use contractions in technical writing.
    The API interface was designed to handle user authentication, and it's been implemented with security in mind.
    This is a very long sentence that contains way too many words and should probably be broken down into multiple shorter sentences to improve readability.
    """
    
    print(f"Test Text:\n{test_text}\n")
    
    # Test 1: Passive Voice Detection
    print("1️⃣ PASSIVE VOICE CHECK:")
    passive_pattern = r'\b(was|were|is|are|been|being)\s+\w+ed\b'
    passive_matches = re.findall(passive_pattern, test_text, re.IGNORECASE)
    if passive_matches:
        print(f"   ❌ Found passive voice: {passive_matches}")
    else:
        print("   ✅ No passive voice found")
    
    # Test 2: Contractions Detection
    print("\n2️⃣ CONTRACTIONS CHECK:")
    contraction_pattern = r"\b\w+'(t|re|ll|ve|d)\b"
    contraction_matches = re.findall(contraction_pattern, test_text)
    if contraction_matches:
        contractions_found = [f"'{match}" for match in contraction_matches]
        print(f"   ❌ Found contractions: {contractions_found}")
    else:
        print("   ✅ No contractions found")
    
    # Test 3: First Person Detection
    print("\n3️⃣ FIRST PERSON CHECK:")
    first_person_pattern = r'\b(I|we|us|our|my|mine)\b'
    first_person_matches = re.findall(first_person_pattern, test_text, re.IGNORECASE)
    if first_person_matches:
        print(f"   ❌ Found first person: {first_person_matches}")
    else:
        print("   ✅ No first person pronouns found")
    
    # Test 4: Sentence Length
    print("\n4️⃣ SENTENCE LENGTH CHECK:")
    sentences = re.split(r'[.!?]+', test_text)
    long_sentences = []
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            word_count = len(sentence.split())
            if word_count > 25:
                long_sentences.append((sentence[:50] + "...", word_count))
    
    if long_sentences:
        print("   ❌ Found long sentences:")
        for sentence, count in long_sentences:
            print(f"      - {count} words: {sentence}")
    else:
        print("   ✅ All sentences are reasonable length")
    
    print("\n✅ Basic functionality test complete!")
    return True

def test_python_installation():
    """Test Python and pip installation"""
    print("\n🐍 Testing Python Installation")
    print("=" * 40)
    
    # Test Python
    try:
        python_version = sys.version
        print(f"✅ Python version: {python_version}")
    except:
        print("❌ Python not found")
        return False
    
    # Test pip
    pip_commands = ['pip', 'pip3', 'python -m pip', 'python3 -m pip']
    pip_found = False
    
    for cmd in pip_commands:
        try:
            result = subprocess.run(cmd.split() + ['--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print(f"✅ Found pip: {cmd} - {result.stdout.strip()}")
                pip_found = True
                break
        except:
            continue
    
    if not pip_found:
        print("❌ pip not found. Try installing with:")
        print("   brew install python")
        print("   or")
        print("   python3 -m ensurepip --upgrade")
        return False
    
    return True

def test_dependencies():
    """Test if required dependencies are installed"""
    print("\n📦 Testing Dependencies")
    print("=" * 30)
    
    required_packages = [
        'langchain',
        'langchain_openai', 
        'python-dotenv',
        'click',
        'pydantic'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} (missing)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📋 To install missing packages:")
        print(f"   pip3 install {' '.join(missing_packages)}")
        return False
    
    return True

def test_project_structure():
    """Test if all project files exist"""
    print("\n📁 Testing Project Structure")
    print("=" * 35)
    
    required_files = [
        'main.py',
        'agent.py', 
        'requirements.txt',
        'tools/style_checker.py',
        'tools/terminology_checker.py',
        'tools/confluence_formatter.py',
        'config/style_rules.json',
        'config/terminology.json',
        'samples/sample_document.txt'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} (missing)")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️  Missing files: {missing_files}")
        return False
    
    return True

def test_tools_individually():
    """Test each tool individually"""
    print("\n🛠️  Testing Individual Tools")
    print("=" * 35)
    
    try:
        # Test style checker
        print("Testing style_checker...")
        from tools.style_checker import check_style_compliance
        result = check_style_compliance("This was written by our team. Don't use contractions.")
        print("✅ Style checker works")
        print(f"   Sample output: {result[:100]}...")
        
    except Exception as e:
        print(f"❌ Style checker failed: {e}")
        return False
    
    try:
        # Test terminology checker
        print("\nTesting terminology_checker...")
        from tools.terminology_checker import check_terminology_consistency
        result = check_terminology_consistency("The API interface provides access to the database.")
        print("✅ Terminology checker works")
        print(f"   Sample output: {result[:100]}...")
        
    except Exception as e:
        print(f"❌ Terminology checker failed: {e}")
        return False
    
    try:
        # Test Confluence formatter
        print("\nTesting confluence_formatter...")
        from tools.confluence_formatter import format_for_confluence
        result = format_for_confluence("# Title\n\nThis is **bold** text.")
        print("✅ Confluence formatter works")
        print(f"   Sample output: {result[:100]}...")
        
    except Exception as e:
        print(f"❌ Confluence formatter failed: {e}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🤖 Technical Writing Assistant - Installation Test")
    print("=" * 55)
    
    # Run tests in order
    tests = [
        ("Basic Functionality", test_basic_functionality),
        ("Python Installation", test_python_installation), 
        ("Project Structure", test_project_structure),
        ("Dependencies", test_dependencies),
        ("Individual Tools", test_tools_individually)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
            if not result:
                print(f"\n⚠️  {test_name} test failed. Fix this before continuing.\n")
        except Exception as e:
            print(f"\n❌ {test_name} test crashed: {e}\n")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*60)
    print("📋 TEST SUMMARY")
    print("="*60)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\nResult: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your Technical Writing Assistant is ready!")
        print("\nTry these commands:")
        print("  python3 main.py setup")
        print("  python3 main.py check samples/sample_document.txt")
        print("  python3 main.py interactive")
    else:
        print("\n🔧 Some tests failed. Follow the suggestions above to fix them.")

if __name__ == "__main__":
    main()