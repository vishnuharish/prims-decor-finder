import streamlit as st
import os
import json
from pathlib import Path
from PIL import Image
import time
from crew_agents import DecorationFinderCrew
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Prim's Decoration Product Finder",
    page_icon="🛋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1F77B4;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .product-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 4px solid #1F77B4;
    }
    .platform-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: bold;
        margin-right: 0.5rem;
    }
    .amazon {
        background-color: #FF9900;
        color: white;
    }
    .target {
        background-color: #CC0000;
        color: white;
    }
    .walmart {
        background-color: #0071CE;
        color: white;
    }
    .stButton>button {
        width: 100%;
        background-color: #1F77B4;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.75rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #E3F2FD;
        margin-left: 2rem;
    }
    .assistant-message {
        background-color: #F5F5F5;
        margin-right: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'crew' not in st.session_state:
    vision_model = os.getenv('VISION_MODEL', 'llama3.2-vision:11b')
    text_model = os.getenv('TEXT_MODEL', 'llama3.2:3b')
    ollama_base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    st.session_state.crew = DecorationFinderCrew(
        vision_model=vision_model,
        text_model=text_model,
        ollama_base_url=ollama_base_url
    )
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None

def save_uploaded_file(uploaded_file) -> str:
    """Save uploaded file and return path"""
    upload_dir = Path("/home/harish/documents/prims-decoration-product-finder/uploads")
    upload_dir.mkdir(exist_ok=True)
    
    file_path = upload_dir / uploaded_file.name
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    return str(file_path)

def display_results(results: dict):
    """Display analysis results in a structured format"""
    
    if "error" in results:
        st.error(f"❌ Error: {results['error']}")
        if 'details' in results:
            st.error(f"Details: {results['details']}")
        return
    
    # Scene Analysis
    st.markdown("### 🎨 Scene Analysis")
    with st.expander("View detailed scene analysis", expanded=True):
        st.write(results.get('scene_analysis', 'No analysis available'))
    
    # Identified Products
    st.markdown("### 📦 Identified Products")
    products = results.get('identified_products', [])
    
    if products:
        cols = st.columns(3)
        for idx, product in enumerate(products):
            with cols[idx % 3]:
                st.info(f"🔹 {product}")
    else:
        st.warning("No products identified")
    
    # Search Results
    st.markdown("### 🛒 Product Search Results")
    search_results = results.get('search_results', {})
    
    if not search_results:
        st.warning("No search results found")
        return
    
    # Display results by product
    for product_name, platforms in search_results.items():
        with st.expander(f"🔍 {product_name}", expanded=False):
            
            # Create tabs for each platform
            platform_tabs = st.tabs(["Amazon", "Target", "Walmart"])
            
            for idx, (platform_name, tab) in enumerate(zip(["Amazon", "Target", "Walmart"], platform_tabs)):
                with tab:
                    platform_results = platforms.get(platform_name, [])
                    
                    if platform_results:
                        for result in platform_results:
                            st.markdown(f"""
                            <div class="product-card">
                                <h4>{result['title']}</h4>
                                <p>{result['snippet'][:200]}...</p>
                                <a href="{result['link']}" target="_blank">
                                    <button style="background-color: #1F77B4; color: white; border: none; 
                                           padding: 8px 16px; border-radius: 5px; cursor: pointer;">
                                        🔗 View on {platform_name}
                                    </button>
                                </a>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.info(f"No results found on {platform_name}")
    
    # Summary
    st.markdown("### 📊 Summary")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Products Identified", results.get('product_count', 0))
    with col2:
        st.metric("Total Links Found", results.get('total_links_found', 0))
    with col3:
        avg_per_product = results.get('total_links_found', 0) / max(results.get('product_count', 1), 1)
        st.metric("Avg Links per Product", f"{avg_per_product:.1f}")

def main():
    """Main application"""
    
    # Header
    st.markdown('<p class="main-header">🛋️ Prim\'s Decoration Product Finder</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Upload a decoration image and find products across Amazon, Target & Walmart</p>', 
                unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Configuration")
        
        st.markdown("#### 🤖 Model Settings")
        vision_model = st.text_input(
            "Vision Model", 
            value=os.getenv('VISION_MODEL', 'llama3.2-vision:11b'),
            help="Ollama vision model for image analysis"
        )
        text_model = st.text_input(
            "Text Model", 
            value=os.getenv('TEXT_MODEL', 'llama3.2:3b'),
            help="Ollama text model for search and coordination"
        )
        
        st.markdown("#### 🔍 Search Settings")
        max_results = st.slider(
            "Max results per platform", 
            min_value=1, 
            max_value=10, 
            value=3
        )
        
        st.markdown("---")
        st.markdown("### 📖 How to Use")
        st.markdown("""
        1. **Upload** a decoration image
        2. **Wait** for AI analysis
        3. **Browse** product results
        4. **Click** links to view products
        """)
        
        st.markdown("---")
        st.markdown("### 🛠️ Requirements")
        st.markdown("""
        - Ollama installed locally
        - llama3.2-vision:11b model
        - llama3.2:3b model
        """)
        
        if st.button("🔄 Reset Chat"):
            st.session_state.messages = []
            st.session_state.analysis_results = None
            st.rerun()
    
    # Main chat interface
    st.markdown("### 💬 Chat Interface")
    
    # Display chat history
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.container():
                st.markdown(f'<div class="chat-message user-message">👤 <strong>You:</strong> {message["content"]}</div>', 
                           unsafe_allow_html=True)
                if "image" in message:
                    st.image(message["image"], width=300)
        else:
            with st.container():
                st.markdown(f'<div class="chat-message assistant-message">🤖 <strong>Assistant:</strong> {message["content"]}</div>', 
                           unsafe_allow_html=True)
    
    # File uploader
    st.markdown("#### 📤 Upload Decoration Image")
    uploaded_file = st.file_uploader(
        "Choose an image...", 
        type=['png', 'jpg', 'jpeg', 'webp'],
        help="Upload a clear image of your decoration or interior design"
    )
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Uploaded Image")
    
    with col2:
        if uploaded_file is not None:
            if st.button("🚀 Analyze Image"):
                # Save uploaded file
                file_path = save_uploaded_file(uploaded_file)
                
                # Add user message
                st.session_state.messages.append({
                    "role": "user",
                    "content": "Please analyze this decoration image and find similar products online.",
                    "image": uploaded_file
                })
                
                # Show processing message
                with st.spinner("🔍 Analyzing image and searching for products... This may take a minute."):
                    # Run the crew
                    results = st.session_state.crew.run(file_path)
                    st.session_state.analysis_results = results
                
                # Add assistant message
                if "error" in results:
                    message_content = f"I encountered an error: {results['error']}"
                else:
                    message_content = f"I've analyzed your image and found {results.get('product_count', 0)} products with {results.get('total_links_found', 0)} shopping links!"
                
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": message_content
                })
                
                st.rerun()
    
    # Display results
    if st.session_state.analysis_results:
        st.markdown("---")
        display_results(st.session_state.analysis_results)
        
        # Download results as JSON
        st.markdown("### 💾 Export Results")
        json_str = json.dumps(st.session_state.analysis_results, indent=2)
        st.download_button(
            label="📥 Download Results as JSON",
            data=json_str,
            file_name="decoration_analysis.json",
            mime="application/json"
        )

if __name__ == "__main__":
    main()
