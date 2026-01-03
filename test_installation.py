#!/usr/bin/env python3
"""
Test script to verify Decoration Product Finder installation
"""

import sys
import subprocess
import importlib

def test_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("✗ Error: Python 3.8+ required")
        return False
    return True

def test_ollama():
    """Check if Ollama is installed and running"""
    try:
        result = subprocess.run(
            ['ollama', 'list'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print("✓ Ollama is installed")
            
            # Check for required models
            output = result.stdout
            has_vision = 'llama3.2-vision' in output
            has_text = 'llama3.2' in output
            
            if has_vision:
                print("✓ llama3.2-vision model found")
            else:
                print("✗ llama3.2-vision model not found")
                print("  Run: ollama pull llama3.2-vision")
            
            if has_text:
                print("✓ llama3.2 model found")
            else:
                print("✗ llama3.2 model not found")
                print("  Run: ollama pull llama3.2")
            
            return has_vision and has_text
        else:
            print("✗ Ollama command failed")
            return False
    except FileNotFoundError:
        print("✗ Ollama not installed")
        print("  Install: curl -fsSL https://ollama.com/install.sh | sh")
        return False
    except Exception as e:
        print(f"✗ Error checking Ollama: {e}")
        return False

def test_dependencies():
    """Check if required Python packages are installed"""
    required_packages = {
        'crewai': 'CrewAI',
        'streamlit': 'Streamlit',
        'PIL': 'Pillow',
        'requests': 'Requests',
        'bs4': 'BeautifulSoup4',
        'transformers': 'Transformers',
        'duckduckgo_search': 'DuckDuckGo Search'
    }
    
    all_installed = True
    for package, name in required_packages.items():
        try:
            importlib.import_module(package)
            print(f"✓ {name} installed")
        except ImportError:
            print(f"✗ {name} not installed")
            all_installed = False
    
    return all_installed

def test_ollama_connection():
    """Test connection to Ollama server"""
    try:
        import requests
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            print("✓ Ollama server is running")
            return True
        else:
            print("✗ Ollama server returned error")
            return False
    except Exception as e:
        print("✗ Cannot connect to Ollama server")
        print("  Run: ollama serve")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Decoration Product Finder - Installation Test")
    print("=" * 50)
    print()
    
    results = []
    
    print("Testing Python version...")
    results.append(test_python_version())
    print()
    
    print("Testing Ollama installation...")
    results.append(test_ollama())
    print()
    
    print("Testing Ollama server connection...")
    results.append(test_ollama_connection())
    print()
    
    print("Testing Python dependencies...")
    results.append(test_dependencies())
    print()
    
    print("=" * 50)
    if all(results):
        print("✓ All tests passed! You're ready to go!")
        print()
        print("Run the application:")
        print("  streamlit run app.py")
    else:
        print("✗ Some tests failed. Please fix the issues above.")
        print()
        print("Quick fixes:")
        print("  1. Install Ollama: curl -fsSL https://ollama.com/install.sh | sh")
        print("  2. Start Ollama: ollama serve")
        print("  3. Pull models: ollama pull llama3.2-vision && ollama pull llama3.2")
        print("  4. Install dependencies: pip install -r requirements.txt")
    print("=" * 50)

if __name__ == "__main__":
    main()
