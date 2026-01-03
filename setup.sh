#!/bin/bash

# Decoration Product Finder - Setup Script
# This script helps set up the application automatically

echo "🛋️  Decoration Product Finder - Setup Script"
echo "=============================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if Python is installed
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓ Python found: $PYTHON_VERSION${NC}"
else
    echo -e "${RED}✗ Python 3 is not installed. Please install Python 3.8 or higher.${NC}"
    exit 1
fi

# Check if Ollama is installed
echo ""
echo "Checking Ollama installation..."
if command -v ollama &> /dev/null; then
    echo -e "${GREEN}✓ Ollama is installed${NC}"
    
    # Check if Ollama is running
    if curl -s http://localhost:11434/api/tags &> /dev/null; then
        echo -e "${GREEN}✓ Ollama is running${NC}"
    else
        echo -e "${YELLOW}⚠ Ollama is installed but not running${NC}"
        echo "  Starting Ollama..."
        ollama serve &
        sleep 3
    fi
else
    echo -e "${RED}✗ Ollama is not installed${NC}"
    echo ""
    echo "Please install Ollama:"
    echo "  macOS/Linux: curl -fsSL https://ollama.com/install.sh | sh"
    echo "  Windows: Download from https://ollama.com/download"
    exit 1
fi

# Check if required models are installed
echo ""
echo "Checking required models..."

check_model() {
    MODEL=$1
    if ollama list | grep -q "$MODEL"; then
        echo -e "${GREEN}✓ Model $MODEL is installed${NC}"
        return 0
    else
        echo -e "${YELLOW}⚠ Model $MODEL is not installed${NC}"
        return 1
    fi
}

MODELS_MISSING=0

if ! check_model "llama3.2-vision"; then
    MODELS_MISSING=1
fi

if ! check_model "llama3.2"; then
    MODELS_MISSING=1
fi

if [ $MODELS_MISSING -eq 1 ]; then
    echo ""
    read -p "Would you like to download the required models now? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Downloading llama3.2-vision (this may take a while)..."
        ollama pull llama3.2-vision
        
        echo "Downloading llama3.2..."
        ollama pull llama3.2
        
        echo -e "${GREEN}✓ Models downloaded successfully${NC}"
    else
        echo -e "${YELLOW}⚠ Please download models manually:${NC}"
        echo "  ollama pull llama3.2-vision"
        echo "  ollama pull llama3.2"
        exit 1
    fi
fi

# Create virtual environment
echo ""
echo "Setting up Python virtual environment..."
if [ -d "venv" ]; then
    echo -e "${YELLOW}⚠ Virtual environment already exists${NC}"
else
    python3 -m venv venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
fi

# Activate virtual environment and install dependencies
echo ""
echo "Installing Python dependencies..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

pip install --upgrade pip 
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Dependencies installed successfully${NC}"
else
    echo -e "${RED}✗ Failed to install dependencies${NC}"
    exit 1
fi

# Create necessary directories
echo ""
echo "Creating necessary directories..."
mkdir -p uploads
echo -e "${GREEN}✓ Directories created${NC}"

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ .env file created${NC}"
else
    echo -e "${YELLOW}⚠ .env file already exists${NC}"
fi

# Final instructions
echo ""
echo "=============================================="
echo -e "${GREEN}✓ Setup completed successfully!${NC}"
echo "=============================================="
echo ""
echo "To start the application:"
echo ""
echo "  1. Activate virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Run the application:"
echo "     streamlit run app.py"
echo ""
echo "  3. Open your browser to:"
echo "     http://localhost:8501"
echo ""
echo -e "${YELLOW}Note: Make sure Ollama is running (ollama serve)${NC}"
echo ""
