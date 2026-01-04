import os
import base64
from crewai import Agent, Task, Crew, Process
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from typing import List, Dict
import json
import requests
from bs4 import BeautifulSoup
import re


class DecorationFinderCrew:
    """
    CrewAI implementation for finding decoration products from images
    With support for Google Custom Search and automatic fallback to DuckDuckGo
    """
    
    def __init__(self, vision_model: str = "llama3.2-vision:11b", 
                 text_model: str = "llama3.2:3b",
                 ollama_base_url: str = "http://localhost:11434",
                 google_api_key: str = None,
                 google_cse_id: str = None,
                 search_engine: str = "auto"):
        """
        Initialize the crew with vision and text models
        
        Args:
            vision_model: Vision model for image analysis
            text_model: Text model for processing
            ollama_base_url: Ollama server URL
            google_api_key: Google Custom Search API key (optional)
            google_cse_id: Google Custom Search Engine ID (optional)
            search_engine: 'google', 'duckduckgo', or 'auto' (tries google, falls back to duckduckgo)
        """
        self.vision_model = vision_model
        self.text_model = text_model
        self.ollama_base_url = ollama_base_url
        
        # Google Search credentials
        self.google_api_key = google_api_key or os.getenv('GOOGLE_API_KEY')
        self.google_cse_id = google_cse_id or os.getenv('GOOGLE_CSE_ID')
        self.search_engine = search_engine or os.getenv('SEARCH_ENGINE', 'auto')
        
        # Determine which search engine to use
        if self.search_engine == 'auto':
            if self.google_api_key and self.google_cse_id:
                self.active_search = 'google'
                print("✅ Using Google Custom Search")
            else:
                self.active_search = 'duckduckgo'
                print("ℹ️ Google credentials not found, using DuckDuckGo")
        else:
            self.active_search = self.search_engine
        
        # Initialize LLMs
        self.vision_llm = ChatOllama(
            model=vision_model,
            base_url=ollama_base_url,
            temperature=0.1
        )
        
        self.text_llm = ChatOllama(
            model=text_model,
            base_url=ollama_base_url,
            temperature=0.3
        )
        
    def encode_image(self, image_path: str) -> str:
        """Encode image to base64"""
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    
    def search_with_google(self, product_name: str, max_results: int = 5) -> List[Dict]:
        """
        Search for products using Google Custom Search API
        """
        results = []
        
        if not self.google_api_key or not self.google_cse_id:
            return []
        
        # Search queries for different platforms
        queries = [
            f"{product_name} site:amazon.com",
            f"{product_name} site:target.com",
            f"{product_name} site:walmart.com"
        ]
        
        try:
            from googleapiclient.discovery import build
            
            # Build Google Custom Search service
            service = build("customsearch", "v1", developerKey=self.google_api_key)
            
            for query in queries:
                try:
                    # Execute search
                    search_result = service.cse().list(
                        q=query,
                        cx=self.google_cse_id,
                        num=3  # 3 results per platform
                    ).execute()
                    
                    # Process results
                    if 'items' in search_result:
                        for item in search_result['items']:
                            url = item.get('link', '')
                            
                            # Extract platform from URL
                            platform = 'Unknown'
                            if 'amazon.com' in url:
                                platform = 'Amazon'
                            elif 'target.com' in url:
                                platform = 'Target'
                            elif 'walmart.com' in url:
                                platform = 'Walmart'
                            
                            results.append({
                                'product_name': product_name,
                                'platform': platform,
                                'title': item.get('title', ''),
                                'link': url,
                                'snippet': item.get('snippet', '')
                            })
                            
                except Exception as e:
                    print(f"Error searching {query}: {str(e)}")
                    continue
                    
        except ImportError:
            print("⚠️ google-api-python-client not installed. Install with: pip install google-api-python-client")
            return []
        except Exception as e:
            print(f"Google Search error: {str(e)}")
            return []
        
        return results[:max_results]
    
    def search_with_duckduckgo(self, product_name: str, max_results: int = 5) -> List[Dict]:
        """
        Search for products using DuckDuckGo
        """
        results = []
        queries = [
            f"{product_name} site:amazon.com",
            f"{product_name} site:target.com",
            f"{product_name} site:walmart.com"
        ]
        
        try:
            from duckduckgo_search import DDGS
            
            with DDGS() as ddgs:
                for query in queries:
                    try:
                        search_results = list(ddgs.text(query, max_results=3))
                        for result in search_results:
                            url = result.get('href', '')
                            platform = 'Unknown'
                            if 'amazon.com' in url:
                                platform = 'Amazon'
                            elif 'target.com' in url:
                                platform = 'Target'
                            elif 'walmart.com' in url:
                                platform = 'Walmart'
                            
                            results.append({
                                'product_name': product_name,
                                'platform': platform,
                                'title': result.get('title', ''),
                                'link': url,
                                'snippet': result.get('body', '')
                            })
                    except Exception as e:
                        print(f"Error searching {query}: {str(e)}")
                        continue
        except ImportError:
            print("⚠️ duckduckgo-search not installed. Install with: pip install duckduckgo-search")
            return []
        except Exception as e:
            print(f"DuckDuckGo search error: {e}")
            return []
        
        return results[:max_results]
    
    def search_products_online(self, product_name: str, max_results: int = 5) -> List[Dict]:
        """
        Search for products across multiple e-commerce platforms
        Automatically uses Google or DuckDuckGo based on configuration
        """
        results = []
        
        # Try primary search engine
        if self.active_search == 'google':
            results = self.search_with_google(product_name, max_results)
            
            # Fallback to DuckDuckGo if Google fails
            if not results:
                print(f"⚠️ Google search failed for {product_name}, trying DuckDuckGo...")
                results = self.search_with_duckduckgo(product_name, max_results)
        else:
            results = self.search_with_duckduckgo(product_name, max_results)
        
        return results
    
    def analyze_image_with_vision(self, image_path: str) -> Dict:
        """
        Direct vision model analysis as fallback/supplement
        """
        try:
            image_base64 = self.encode_image(image_path)
            
            message = HumanMessage(
                content=[
                    {
                        "type": "text",
                        "text": """Analyze this decoration image and list all visible products/items.
                        For each item, provide: type, color, material (if visible), and style.
                        Format: Product Type: Description"""
                    },
                    {
                        "type": "image_url",
                        "image_url": f"data:image/jpeg;base64,{image_base64}"
                    }
                ]
            )
            
            response = self.vision_llm.invoke([message])
            return {"analysis": response.content}
        except Exception as e:
            return {"error": str(e)}
    
    def run(self, image_path: str) -> Dict:
        """
        Execute the complete workflow
        """
        try:
            # First, do direct vision analysis to extract products
            print("🔍 Analyzing image with vision model...")
            vision_analysis = self.analyze_image_with_vision(image_path)
            
            if "error" in vision_analysis:
                return {"error": f"Vision analysis failed: {vision_analysis['error']}"}
            
            # Extract product names from vision analysis
            products_text = vision_analysis.get('analysis', '')
            print(f"\n📦 Products identified:\n{products_text}\n")
            
            # Parse products from the analysis
            products = []
            lines = products_text.split('\n')
            for line in lines:
                line = line.strip()
                if line and (':' in line or '-' in line):
                    # Clean up the product name
                    product = re.sub(r'^[-•*\d.]+\s*', '', line)
                    product = product.split(':')[0].strip()
                    if len(product) > 3:  # Avoid very short matches
                        products.append(product)
            
            # If we couldn't parse products, extract key nouns
            if not products:
                # Extract potential product names (nouns)
                words = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', products_text)
                products = list(set(words))[:10]  # Limit to 10 unique items
            
            search_engine_name = "Google Custom Search" if self.active_search == 'google' else "DuckDuckGo"
            print(f"🔍 Searching for {len(products)} products using {search_engine_name}...\n")
            
            # Search for each product
            all_results = []
            for product in products[:8]:  # Limit to 8 products to avoid too many searches
                print(f"   Searching: {product}")
                search_results = self.search_products_online(product, max_results=5)
                all_results.extend(search_results)
            
            # Organize results by platform and product
            organized_results = {}
            for result in all_results:
                product = result['product_name']
                if product not in organized_results:
                    organized_results[product] = {
                        'Amazon': [],
                        'Target': [],
                        'Walmart': []
                    }
                platform = result['platform']
                if platform in organized_results[product]:
                    organized_results[product][platform].append({
                        'title': result['title'],
                        'link': result['link'],
                        'snippet': result['snippet']
                    })
            
            # Create final response
            final_result = {
                "scene_analysis": products_text,
                "identified_products": products,
                "product_count": len(products),
                "search_results": organized_results,
                "total_links_found": len(all_results),
                "search_engine": search_engine_name
            }
            
            return final_result
            
        except Exception as e:
            return {"error": str(e), "details": "Failed to execute the crew workflow"}