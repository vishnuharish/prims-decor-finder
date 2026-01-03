"""
Test script to verify the Decoration Finder setup
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing imports...")
    
    try:
        import streamlit
        print("✓ Streamlit imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import Streamlit: {e}")
        return False
    
    try:
        import crewai
        print("✓ CrewAI imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import CrewAI: {e}")
        return False
    
    try:
        from langchain_ollama import ChatOllama
        print("✓ LangChain Ollama imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import LangChain Ollama: {e}")
        return False
    
    try:
        from PIL import Image
        print("✓ PIL imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import PIL: {e}")
        return False
    
    try:
        from duckduckgo_search import DDGS
        print("✓ DuckDuckGo Search imported successfully")
    except ImportError as e:
        print(f"✗ Failed to import DuckDuckGo Search: {e}")
        return False
    
    return True

def test_ollama_connection():
    """Test connection to Ollama"""
    print("\nTesting Ollama connection...")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✓ Ollama is running and accessible")
            
            # Check for required models
            models = response.json().get('models', [])
            model_names = [model['name'] for model in models]
            
            if any('llama3.2-vision' in name for name in model_names):
                print("✓ Vision model found")
            else:
                print("✗ Vision model (llama3.2-vision:11b) not found")
                print("  Run: ollama pull llama3.2-vision:11b")
            
            if any('llama3.2:3b' in name for name in model_names):
                print("✓ Text model found")
            else:
                print("✗ Text model (llama3.2:3b) not found")
                print("  Run: ollama pull llama3.2:3b")
            
            return True
        else:
            print(f"✗ Ollama returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to Ollama. Make sure it's running:")
        print("  Run: ollama serve")
        return False
    except Exception as e:
        print(f"✗ Error testing Ollama: {e}")
        return False

def test_file_structure():
    """Test if required files exist"""
    print("\nTesting file structure...")
    
    required_files = [
        'app.py',
        'crew_agents.py',
        'requirements.txt',
        '.env.example'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} not found")
            all_exist = False
    
    # Check if .env exists
    if os.path.exists('.env'):
        print("✓ .env configuration file exists")
    else:
        print("⚠ .env file not found (optional, will use defaults)")
    
    return all_exist

def main():
    print("=" * 50)
    print("Decoration Finder - Setup Test")
    print("=" * 50)
    print()
    
    success = True
    
    # Test imports
    if not test_imports():
        success = False
        print("\n⚠ Some packages are missing. Run: pip install -r requirements.txt")
    
    # Test file structure
    if not test_file_structure():
        success = False
    
    # Test Ollama
    if not test_ollama_connection():
        success = False
    
    print("\n" + "=" * 50)
    if success:
        print("✓ All tests passed! You're ready to run the application.")
        print("\nStart the app with: streamlit run app.py")
    else:
        print("✗ Some tests failed. Please fix the issues above.")
    print("=" * 50)

if __name__ == "__main__":
    main()
