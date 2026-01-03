# 🛋️ Decoration Product Finder - Agentic AI Application

An intelligent AI-powered application that analyzes decoration images, identifies products, and finds them across Amazon, Target, and Walmart with the best prices.

## 🌟 Features

- **Image Analysis**: Uses vision AI to identify all products in decoration images
- **Scene Description**: Provides detailed context about the decoration style and theme
- **Multi-Platform Search**: Searches across Amazon, Target, and Walmart
- **Price Comparison**: Finds products across multiple platforms for price comparison
- **Interactive UI**: Beautiful Streamlit chat interface for easy interaction
- **100% Open Source**: Uses only open-source models and tools

## 🏗️ Architecture

The application uses **CrewAI** with 4 specialized agents:

1. **Image Analysis Specialist**: Extracts products from images using vision models
2. **Interior Design Scene Analyst**: Describes the overall decoration scene
3. **E-commerce Product Research Specialist**: Searches products across platforms
4. **Workflow Coordination Manager**: Manages the entire pipeline

## 🔧 Technology Stack

- **CrewAI**: Multi-agent orchestration framework
- **Ollama**: Local LLM inference (open-source)
- **Llama 3.2 Vision**: Image analysis model
- **Llama 3.2 3B**: Text processing model
- **Streamlit**: Web UI framework
- **DuckDuckGo Search**: Web search API
- **Python**: Core programming language

## 📋 Prerequisites

1. **Ollama Installation**
   ```bash
   # Install Ollama (visit https://ollama.ai)
   curl -fsSL https://ollama.com/install.sh | sh
   ```

2. **Download Required Models**
   ```bash
   # Pull vision model (11B parameters - ~7GB)
   ollama pull llama3.2-vision:11b
   
   # Pull text model (3B parameters - ~2GB)
   ollama pull llama3.2:3b
   ```

3. **Python 3.8+**
   ```bash
   python --version  # Should be 3.8 or higher
   ```

## 🚀 Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd decoration_finder
   ```

2. **Create virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env if needed (default settings should work)
   ```

## 🎯 Usage

### Running the Application

1. **Start Ollama** (if not already running)
   ```bash
   ollama serve
   ```

2. **Launch the Streamlit app**
   ```bash
   streamlit run app.py
   ```

3. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

### Using the Application

1. **Upload Image**: Click "Browse files" and select a decoration image
2. **Analyze**: Click "🚀 Analyze Image" button
3. **Wait**: The AI will analyze the image (30-60 seconds)
4. **Browse Results**: View identified products and shopping links
5. **Click Links**: Open products directly on Amazon, Target, or Walmart
6. **Download**: Export results as JSON for later reference

## 📁 Project Structure

```
decoration_finder/
├── app.py                  # Streamlit UI application
├── crew_agents.py          # CrewAI agents and logic
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── .env                   # Your local configuration (create this)
├── README.md              # This file
└── uploads/               # Uploaded images (auto-created)
```

## 🔍 How It Works

### Workflow Pipeline

```
1. Image Upload → User uploads decoration image
                ↓
2. Vision Analysis → Llama 3.2 Vision identifies products
                ↓
3. Scene Description → AI describes the overall scene
                ↓
4. Product Search → Searches each product on e-commerce sites
                ↓
5. Results Compilation → Organizes results by product and platform
                ↓
6. Display → Shows results in interactive UI
```

### Agent Responsibilities

- **Agent 1 (Image Analyzer)**: 
  - Processes image with vision model
  - Identifies products, colors, materials
  - Categorizes by type and style

- **Agent 2 (Scene Describer)**: 
  - Analyzes overall aesthetic
  - Identifies design themes
  - Provides context for products

- **Agent 3 (Product Searcher)**: 
  - Searches e-commerce platforms
  - Extracts product information
  - Compiles shopping links

- **Agent 4 (Pipeline Manager)**: 
  - Coordinates all agents
  - Ensures quality results
  - Compiles final report

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434

# Model Configuration
VISION_MODEL=llama3.2-vision:11b
TEXT_MODEL=llama3.2:3b

# Search Configuration
MAX_SEARCH_RESULTS=5
```

### Model Options

You can use different Ollama models:

**Vision Models:**
- `llama3.2-vision:11b` (Recommended) - 7GB
- `llama3.2-vision:90b` (More accurate) - 55GB
- `bakllava` (Alternative) - 4.5GB

**Text Models:**
- `llama3.2:3b` (Recommended) - 2GB
- `llama3.2:1b` (Faster, less accurate) - 1.3GB
- `llama3.1:8b` (More capable) - 4.7GB

## 🎨 Example Use Cases

1. **Interior Design**: Find products from Pinterest inspiration images
2. **Home Decoration**: Identify items in room photos
3. **Furniture Shopping**: Locate specific pieces from magazine photos
4. **Budget Planning**: Compare prices across platforms
5. **Style Matching**: Find similar products to existing decor

## 🐛 Troubleshooting

### Common Issues

**1. "Connection refused" error**
```bash
# Make sure Ollama is running
ollama serve
```

**2. "Model not found" error**
```bash
# Pull the required models
ollama pull llama3.2-vision:11b
ollama pull llama3.2:3b
```

**3. Slow performance**
- Vision models are computationally intensive
- First run is slower (model loading)
- Consider using smaller models for faster results
- Ensure adequate RAM (8GB minimum, 16GB recommended)

**4. No search results**
- Check internet connection
- DuckDuckGo may rate-limit searches
- Try fewer products or wait a moment

**5. Import errors**
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

## 🔒 Privacy & Security

- All processing happens locally on your machine
- Images are not sent to external services (except for web search)
- No data is stored permanently (unless you save results)
- Search queries are sent through DuckDuckGo (respects privacy)

## 📊 Performance Tips

1. **Use GPU**: If you have a GPU, Ollama will use it automatically
2. **Image Size**: Resize large images to 1024x1024 for faster processing
3. **Model Selection**: Use smaller models for faster results
4. **Batch Processing**: Analyze multiple images in sequence
5. **Result Caching**: Save JSON results to avoid re-analyzing

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share improvements

## 📝 Notes

- First-time model loading takes longer (downloading weights)
- Vision analysis typically takes 20-60 seconds per image
- Search results depend on product availability and naming
- Some products may not have exact matches across all platforms
- Price information is not extracted (visit links for current prices)

## 🎯 Future Enhancements

Potential improvements:
- [ ] Price extraction and comparison
- [ ] Real-time price tracking
- [ ] Product similarity matching
- [ ] Style-based recommendations
- [ ] Batch image processing
- [ ] Export to shopping lists
- [ ] Browser extension
- [ ] Mobile app

## 📚 Resources

- **Ollama**: https://ollama.ai
- **CrewAI**: https://github.com/joaomdmoura/crewAI
- **Streamlit**: https://streamlit.io
- **Llama Models**: https://llama.meta.com

## 📄 License

This project is open-source and available for personal and commercial use.

## 🙏 Acknowledgments

- Meta AI for Llama models
- Ollama team for local inference
- CrewAI for agent orchestration
- Streamlit for the UI framework

---

**Happy Decorating! 🛋️✨**

For questions or support, please open an issue on GitHub.
