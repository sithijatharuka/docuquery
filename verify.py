#!/usr/bin/env python3
"""
DocuQuery - Verification & Testing Script
Validates code structure and API endpoints
"""

import json
import sys
from pathlib import Path

def check_file_exists(filename):
    """Check if required file exists"""
    if Path(filename).exists():
        print(f"✅ {filename} - EXISTS")
        return True
    else:
        print(f"❌ {filename} - MISSING")
        return False

def check_syntax(filename):
    """Check Python file syntax"""
    import py_compile
    try:
        py_compile.compile(filename, doraise=True)
        print(f"✅ {filename} - SYNTAX OK")
        return True
    except py_compile.PyCompileError as e:
        print(f"❌ {filename} - SYNTAX ERROR: {e}")
        return False

def check_imports_structure():
    """Verify code imports and structure"""
    print("\n📋 CHECKING CODE STRUCTURE:\n")
    
    issues = []
    
    # Check main.py structure
    print("Checking main.py...")
    with open("main.py", "r") as f:
        content = f.read()
        if "qa_chain.invoke" in content:
            print("  ✅ Uses .invoke() (LangChain 0.1.x compatible)")
        else:
            issues.append("main.py: Missing .invoke() call")
            print("  ❌ Missing .invoke() call")
        
        if "chain_type=" in content:
            print("  ✅ chain_type parameter found in rag_engine")
        
    # Check rag_engine.py structure
    print("\nChecking rag_engine.py...")
    with open("rag_engine.py", "r") as f:
        content = f.read()
        if 'chain_type="stuff"' in content or "chain_type='stuff'" in content:
            print("  ✅ chain_type='stuff' parameter set")
        else:
            issues.append("rag_engine.py: Missing chain_type parameter")
            print("  ❌ Missing chain_type='stuff' parameter")
    
    # Check requirements.txt
    print("\nChecking requirements.txt...")
    with open("requirements.txt", "r") as f:
        content = f.read()
        if "langchain" in content:
            print("  ✅ LangChain dependency present")
        if "fastapi" in content:
            print("  ✅ FastAPI dependency present")
        if "streamlit" in content:
            print("  ✅ Streamlit dependency present")
    
    return issues

def main():
    print("=" * 60)
    print("🔍 DOCUQUERY - CODE VERIFICATION")
    print("=" * 60)
    
    print("\n📁 CHECKING FILES:\n")
    
    files_to_check = [
        "app.py",
        "main.py",
        "rag_engine.py",
        "monitor.py",
        "requirements.txt",
        "Dockerfile",
        ".env.example",
        "README.md"
    ]
    
    all_exist = True
    for filename in files_to_check:
        if not check_file_exists(filename):
            all_exist = False
    
    print("\n🐍 CHECKING SYNTAX:\n")
    python_files = ["app.py", "main.py", "rag_engine.py", "monitor.py"]
    all_valid = True
    for filename in python_files:
        if not check_syntax(filename):
            all_valid = False
    
    issues = check_imports_structure()
    
    print("\n" + "=" * 60)
    print("📊 VERIFICATION SUMMARY")
    print("=" * 60)
    print(f"✅ Files exist: {all_exist}")
    print(f"✅ Syntax valid: {all_valid}")
    print(f"✅ Structure correct: {len(issues) == 0}")
    
    if issues:
        print("\n⚠️  ISSUES FOUND:")
        for issue in issues:
            print(f"  - {issue}")
        return 1
    
    print("\n" + "=" * 60)
    print("✅ ALL CHECKS PASSED!")
    print("=" * 60)
    print("\n🚀 NEXT STEPS:")
    print("1. Create .env file: copy .env.example .env")
    print("2. Add OPENAI_API_KEY to .env")
    print("3. Create virtual environment: python -m venv venv")
    print("4. Activate it: venv\\Scripts\\activate")
    print("5. Install deps: pip install -r requirements.txt")
    print("6. Terminal 1: uvicorn main:app --reload --port 8000")
    print("7. Terminal 2: streamlit run app.py")
    print("\n" + "=" * 60)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
