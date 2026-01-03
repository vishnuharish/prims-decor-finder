# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

Before you start, ensure you have:
- Python 3.8 or higher installed
- At least 10GB free disk space (for models)
- 8GB RAM minimum (16GB recommended)
- Internet connection (for initial setup)

## Step-by-Step Setup

### 1. Install Ollama

**Mac/Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Windows:**
Download from https://ollama.ai and run the installer.

### 2. Start Ollama
```bash
ollama serve
```
Keep this terminal open.

### 3. Download AI Models (in a new terminal)

**Vision Model** (~7GB, takes 5-10 minutes):
```bash
ollama pull llama3.2-vision:11b
```

**Text Model** (~2GB, takes 2-5 minutes):
```bash
ollama pull llama3.2:3b
```

### 4. Setup Python Environment

Navigate to the project directory:
```bash
cd decoration_finder
```

Run the automated setup (Mac/Linux):
```bash
./setup.sh
```

Or manually (all platforms):
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Create config file
cp .env.example .env
```

### 5. Launch the Application

**Easy way** (Mac/Linux):
```bash
./run.sh
```

**Manual way** (all platforms):
```bash
# Make sure Ollama is running in another terminal
# Activate virtual environment if not already active
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate     # Windows

# Run the app
streamlit run app.py
```

### 6. Use the Application

1. Browser opens automatically at `http://localhost:8501`
2. Click "Browse files" to upload a decoration image
3. Click "🚀 Analyze Image"
4. Wait 30-60 seconds for analysis
5. Browse products and click links to shop!

## Troubleshooting

### "Connection refused" error
→ Make sure Ollama is running: `ollama serve`

### "Model not found" error
→ Pull the models:
```bash
ollama pull llama3.2-vision:11b
ollama pull llama3.2:3b
```

### "Module not found" error
→ Install dependencies: `pip install -r requirements.txt`

### Slow performance
→ First run is slower (loading models)
→ Ensure you have enough RAM
→ Consider using smaller models

## Testing Your Setup

Before running the full app, test your setup:
```bash
python test_setup.py
```

This will verify:
- ✓ All packages installed
- ✓ Ollama is running
- ✓ Required models are available
- ✓ Files are in place

## What to Expect

### First Time
- Model loading: 30-60 seconds
- Image analysis: 30-60 seconds
- Product search: 15-30 seconds
- **Total: 1-2 minutes**

### Subsequent Uses
- Image analysis: 20-40 seconds
- Product search: 15-30 seconds
- **Total: 35-70 seconds**

## Example Workflow

```
1. Upload image → "living_room.jpg"
2. Click Analyze → AI processing...
3. View Results →
   ✓ Scene: "Modern minimalist living room"
   ✓ Products: Sofa, Coffee table, Lamp, Rug, Cushions
   ✓ Links: 25 products found across 3 platforms
4. Click links → Shop on Amazon/Target/Walmart
5. Download JSON → Save results for later
```

## Tips for Best Results

### Image Quality
- Use clear, well-lit photos
- Avoid blurry or dark images
- Multiple angles work better
- Close-ups capture more detail

### Product Identification
- More visible products = better results
- Clear brand names help
- Distinctive items are easier to find
- Generic items may have many matches

### Search Results
- Not all products will be found
- Generic items may have many options
- Some platforms may not have specific items
- Prices change frequently (visit links for current pricing)

## Need Help?

1. Check the full README.md
2. Run test_setup.py to diagnose issues
3. Ensure Ollama models are downloaded
4. Check internet connection for searches
5. Restart Ollama if it becomes unresponsive

## Next Steps

Once you're up and running:
- Try different decoration styles
- Compare prices across platforms
- Export results as JSON
- Share with friends!

---

**Happy decorating! 🛋️✨**
