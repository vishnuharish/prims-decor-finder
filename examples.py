"""
Examples of using the Decoration Finder with Google Search Integration

This file contains various usage examples showing:
1. Basic usage with DuckDuckGo (no API key needed)
2. Using Google Custom Search API
3. Automatic fallback between search engines
4. Custom configuration options
5. Error handling examples
"""

import os
from pathlib import Path
from crew_agents import DecorationFinderCrew
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# ============================================================================
# Example 1: Basic Usage with DuckDuckGo (No API Key Required)
# ============================================================================

def example_basic_usage():
    """
    Simplest usage - uses DuckDuckGo by default
    No API keys required
    """
    print("="*60)
    print("Example 1: Basic Usage with DuckDuckGo")
    print("="*60)
    
    # Initialize crew (will auto-detect no Google credentials and use DuckDuckGo)
    crew = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:3b",
        ollama_base_url="http://localhost:11434"
    )
    
    # Analyze an image
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if Path(image_path).exists():
        print(f"\nAnalyzing image: {image_path}")
        result = crew.run(image_path)
        
        # Display results
        print(f"\n✅ Analysis Complete!")
        print(f"Search Engine: {result.get('search_engine', 'N/A')}")
        print(f"Products Found: {result.get('product_count', 0)}")
        print(f"Shopping Links: {result.get('total_links_found', 0)}")
    else:
        print(f"❌ Image not found: {image_path}")
        print("Please provide a valid image path")


# ============================================================================
# Example 2: Using Google Custom Search API
# ============================================================================

def example_google_search():
    """
    Using Google Custom Search API for better results
    Requires GOOGLE_API_KEY and GOOGLE_CSE_ID in .env file
    """
    print("\n" + "="*60)
    print("Example 2: Using Google Custom Search")
    print("="*60)
    
    # Get credentials from environment
    google_api_key = os.getenv('GOOGLE_API_KEY')
    google_cse_id = os.getenv('GOOGLE_CSE_ID')
    
    if not google_api_key or not google_cse_id:
        print("\n⚠️  Google credentials not found in .env file")
        print("Add the following to your .env file:")
        print("GOOGLE_API_KEY=your_api_key")
        print("GOOGLE_CSE_ID=your_cse_id")
        return
    
    # Initialize crew with Google Search
    crew = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:3b",
        ollama_base_url="http://localhost:11434",
        google_api_key=google_api_key,
        google_cse_id=google_cse_id,
        search_engine="google"  # Force Google
    )
    
    # Analyze an image
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if Path(image_path).exists():
        print(f"\nAnalyzing image with Google Search: {image_path}")
        result = crew.run(image_path)
        
        # Display results
        print(f"\n✅ Analysis Complete!")
        print(f"Search Engine: {result.get('search_engine', 'N/A')}")
        print(f"Products Found: {result.get('product_count', 0)}")
        print(f"Shopping Links: {result.get('total_links_found', 0)}")
    else:
        print(f"❌ Image not found: {image_path}")


# ============================================================================
# Example 3: Automatic Fallback (Recommended)
# ============================================================================

def example_auto_fallback():
    """
    Smart mode - tries Google first, falls back to DuckDuckGo if needed
    Best of both worlds!
    """
    print("\n" + "="*60)
    print("Example 3: Automatic Fallback Mode (Recommended)")
    print("="*60)
    
    # Initialize with auto mode
    crew = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:3b",
        ollama_base_url="http://localhost:11434",
        search_engine="auto"  # Will use Google if available, else DuckDuckGo
    )
    
    print(f"\n🔍 Active Search Engine: {crew.active_search}")
    
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if Path(image_path).exists():
        print(f"\nAnalyzing image: {image_path}")
        result = crew.run(image_path)
        
        print(f"\n✅ Analysis Complete!")
        print(f"Search Engine Used: {result.get('search_engine', 'N/A')}")
        print(f"Products Found: {result.get('product_count', 0)}")
        print(f"Shopping Links: {result.get('total_links_found', 0)}")


# ============================================================================
# Example 4: Processing Multiple Images
# ============================================================================

def example_batch_processing():
    """
    Process multiple images in batch
    """
    print("\n" + "="*60)
    print("Example 4: Batch Processing Multiple Images")
    print("="*60)
    
    # Initialize crew once
    crew = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:3b",
        search_engine="auto"
    )
    
    # List of images to process
    image_paths = [
        "images/living_room_1.jpg",
        "images/bedroom_1.jpg",
        "images/office_1.jpg"
    ]
    
    results = []
    
    for i, image_path in enumerate(image_paths, 1):
        if Path(image_path).exists():
            print(f"\n[{i}/{len(image_paths)}] Processing: {image_path}")
            result = crew.run(image_path)
            results.append({
                'image': image_path,
                'result': result
            })
            print(f"   ✅ Found {result.get('product_count', 0)} products")
        else:
            print(f"   ⚠️  Image not found: {image_path}")
    
    # Summary
    print("\n" + "="*60)
    print("Batch Processing Summary")
    print("="*60)
    total_products = sum(r['result'].get('product_count', 0) for r in results)
    total_links = sum(r['result'].get('total_links_found', 0) for r in results)
    print(f"Images Processed: {len(results)}")
    print(f"Total Products: {total_products}")
    print(f"Total Links: {total_links}")


# ============================================================================
# Example 5: Detailed Results Analysis
# ============================================================================

def example_detailed_analysis():
    """
    Show detailed breakdown of results
    """
    print("\n" + "="*60)
    print("Example 5: Detailed Results Analysis")
    print("="*60)
    
    crew = DecorationFinderCrew(search_engine="auto")
    
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if not Path(image_path).exists():
        print(f"❌ Image not found: {image_path}")
        return
    
    print(f"\nAnalyzing: {image_path}")
    result = crew.run(image_path)
    
    # Scene Analysis
    print("\n" + "-"*60)
    print("SCENE ANALYSIS")
    print("-"*60)
    print(result.get('scene_analysis', 'N/A'))
    
    # Identified Products
    print("\n" + "-"*60)
    print("IDENTIFIED PRODUCTS")
    print("-"*60)
    products = result.get('identified_products', [])
    for i, product in enumerate(products, 1):
        print(f"{i}. {product}")
    
    # Search Results by Product
    print("\n" + "-"*60)
    print("SEARCH RESULTS BY PRODUCT")
    print("-"*60)
    search_results = result.get('search_results', {})
    
    for product, platforms in search_results.items():
        print(f"\n📦 {product}")
        for platform, items in platforms.items():
            if items:
                print(f"   {platform}: {len(items)} results")
                for item in items[:2]:  # Show first 2
                    print(f"      • {item['title'][:50]}...")
                    print(f"        {item['link']}")
    
    # Statistics
    print("\n" + "-"*60)
    print("STATISTICS")
    print("-"*60)
    print(f"Search Engine: {result.get('search_engine', 'N/A')}")
    print(f"Products Found: {result.get('product_count', 0)}")
    print(f"Total Links: {result.get('total_links_found', 0)}")
    
    # Links by platform
    amazon_count = sum(len(p.get('Amazon', [])) for p in search_results.values())
    target_count = sum(len(p.get('Target', [])) for p in search_results.values())
    walmart_count = sum(len(p.get('Walmart', [])) for p in search_results.values())
    
    print(f"Amazon Links: {amazon_count}")
    print(f"Target Links: {target_count}")
    print(f"Walmart Links: {walmart_count}")


# ============================================================================
# Example 6: Error Handling
# ============================================================================

def example_error_handling():
    """
    Demonstrate proper error handling
    """
    print("\n" + "="*60)
    print("Example 6: Error Handling")
    print("="*60)
    
    crew = DecorationFinderCrew(search_engine="auto")
    
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    try:
        # Check if image exists
        if not Path(image_path).exists():
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        # Check if Ollama is running
        import requests
        try:
            requests.get("http://localhost:11434", timeout=2)
        except:
            raise ConnectionError("Ollama is not running. Start it with: ollama serve")
        
        # Run analysis
        print(f"\nAnalyzing: {image_path}")
        result = crew.run(image_path)
        
        # Check for errors in result
        if 'error' in result:
            print(f"❌ Error: {result['error']}")
            if 'details' in result:
                print(f"   Details: {result['details']}")
        else:
            print(f"✅ Success!")
            print(f"   Products: {result.get('product_count', 0)}")
            print(f"   Links: {result.get('total_links_found', 0)}")
    
    except FileNotFoundError as e:
        print(f"❌ File Error: {e}")
        print("   Make sure the image path is correct")
    
    except ConnectionError as e:
        print(f"❌ Connection Error: {e}")
        print("   Start Ollama with: ollama serve")
    
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        print("   Check the logs for more details")


# ============================================================================
# Example 7: Custom Configuration
# ============================================================================

def example_custom_configuration():
    """
    Show various configuration options
    """
    print("\n" + "="*60)
    print("Example 7: Custom Configuration Options")
    print("="*60)
    
    # Option A: Use smaller models for faster processing
    print("\nOption A: Fast Mode (smaller models)")
    crew_fast = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:1b",  # Smaller, faster
        search_engine="duckduckgo"  # DuckDuckGo is faster, no API limits
    )
    print(f"   Text Model: {crew_fast.text_model}")
    print(f"   Search: {crew_fast.active_search}")
    
    # Option B: Use larger models for better quality
    print("\nOption B: Quality Mode (larger models)")
    crew_quality = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.1:8b",  # Larger, more capable
        search_engine="google"  # Google for better results
    )
    print(f"   Text Model: {crew_quality.text_model}")
    print(f"   Search: {crew_quality.active_search}")
    
    # Option C: Balanced (default)
    print("\nOption C: Balanced Mode (recommended)")
    crew_balanced = DecorationFinderCrew(
        vision_model="llama3.2-vision:11b",
        text_model="llama3.2:3b",
        search_engine="auto"  # Smart switching
    )
    print(f"   Text Model: {crew_balanced.text_model}")
    print(f"   Search: {crew_balanced.active_search}")


# ============================================================================
# Example 8: Save Results to File
# ============================================================================

def example_save_results():
    """
    Save analysis results to JSON file
    """
    print("\n" + "="*60)
    print("Example 8: Save Results to File")
    print("="*60)
    
    crew = DecorationFinderCrew(search_engine="auto")
    
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if Path(image_path).exists():
        print(f"\nAnalyzing: {image_path}")
        result = crew.run(image_path)
        
        # Save to JSON
        output_file = "decoration_analysis_results.json"
        
        import json
        with open(output_file, 'w') as f:
            json.dump(result, f, indent=2)
        
        print(f"\n✅ Results saved to: {output_file}")
        print(f"   Products: {result.get('product_count', 0)}")
        print(f"   Links: {result.get('total_links_found', 0)}")
        print(f"   File size: {Path(output_file).stat().st_size / 1024:.1f} KB")
    else:
        print(f"❌ Image not found: {image_path}")


# ============================================================================
# Example 9: Compare Search Engines
# ============================================================================

def example_compare_search_engines():
    """
    Compare results from different search engines
    """
    print("\n" + "="*60)
    print("Example 9: Compare Search Engines")
    print("="*60)
    
    image_path = "./uploads/IMG-20250630-WA0007.jpg"
    
    if not Path(image_path).exists():
        print(f"❌ Image not found: {image_path}")
        return
    
    # Test with DuckDuckGo
    print("\nTesting with DuckDuckGo...")
    crew_ddg = DecorationFinderCrew(search_engine="duckduckgo")
    result_ddg = crew_ddg.run(image_path)
    
    # Test with Google (if available)
    print("\nTesting with Google...")
    crew_google = DecorationFinderCrew(search_engine="google")
    result_google = crew_google.run(image_path)
    
    # Compare
    print("\n" + "-"*60)
    print("COMPARISON")
    print("-"*60)
    
    print(f"\nDuckDuckGo:")
    print(f"  Products: {result_ddg.get('product_count', 0)}")
    print(f"  Links: {result_ddg.get('total_links_found', 0)}")
    
    print(f"\nGoogle:")
    if 'error' in result_google:
        print(f"  Status: Not configured or error")
        print(f"  Error: {result_google.get('error', 'N/A')}")
    else:
        print(f"  Products: {result_google.get('product_count', 0)}")
        print(f"  Links: {result_google.get('total_links_found', 0)}")


# ============================================================================
# Example 10: Integration with Streamlit (Snippet)
# ============================================================================

def example_streamlit_integration():
    """
    Show how to integrate with Streamlit app
    """
    print("\n" + "="*60)
    print("Example 10: Streamlit Integration (Code Snippet)")
    print("="*60)
    
    code = """
# In your Streamlit app (app.py)

import streamlit as st
from crew_agents import DecorationFinderCrew
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize crew in session state
if 'crew' not in st.session_state:
    st.session_state.crew = DecorationFinderCrew(
        vision_model=os.getenv('VISION_MODEL', 'llama3.2-vision:11b'),
        text_model=os.getenv('TEXT_MODEL', 'llama3.2:3b'),
        ollama_base_url=os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434'),
        google_api_key=os.getenv('GOOGLE_API_KEY'),
        google_cse_id=os.getenv('GOOGLE_CSE_ID'),
        search_engine=os.getenv('SEARCH_ENGINE', 'auto')
    )

# File upload
uploaded_file = st.file_uploader("Choose an image", type=['png', 'jpg', 'jpeg'])

if uploaded_file and st.button("Analyze"):
    # Save uploaded file
    with open("temp_image.jpg", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Run analysis
    with st.spinner("Analyzing image..."):
        result = st.session_state.crew.run("temp_image.jpg")
    
    # Display results
    if 'error' in result:
        st.error(f"Error: {result['error']}")
    else:
        st.success(f"Found {result['product_count']} products!")
        st.json(result)
    """
    
    print("\nStreamlit Integration Code:")
    print(code)


# ============================================================================
# Main Function - Run All Examples
# ============================================================================

def main():
    """
    Run examples based on command line arguments
    """
    import sys
    
    examples = {
        '1': ('Basic Usage (DuckDuckGo)', example_basic_usage),
        '2': ('Google Search', example_google_search),
        '3': ('Auto Fallback', example_auto_fallback),
        '4': ('Batch Processing', example_batch_processing),
        '5': ('Detailed Analysis', example_detailed_analysis),
        '6': ('Error Handling', example_error_handling),
        '7': ('Custom Configuration', example_custom_configuration),
        '8': ('Save Results', example_save_results),
        '9': ('Compare Search Engines', example_compare_search_engines),
        '10': ('Streamlit Integration', example_streamlit_integration),
    }
    
    if len(sys.argv) > 1:
        # Run specific example
        example_num = sys.argv[1]
        if example_num in examples:
            name, func = examples[example_num]
            print(f"\nRunning Example {example_num}: {name}")
            func()
        else:
            print(f"Invalid example number: {example_num}")
            print_menu(examples)
    else:
        # Show menu
        print_menu(examples)


def print_menu(examples):
    """Print example menu"""
    print("\n" + "="*60)
    print("Decoration Finder - Usage Examples")
    print("="*60)
    print("\nAvailable Examples:")
    for num, (name, _) in examples.items():
        print(f"  {num}. {name}")
    
    print("\nUsage:")
    print("  python examples.py [example_number]")
    print("\nExample:")
    print("  python examples.py 1     # Run example 1")
    print("  python examples.py       # Show this menu")
    print("\n" + "="*60)


# ============================================================================
# Run Examples
# ============================================================================

if __name__ == "__main__":
    main()
