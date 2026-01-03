from crewai_tools import BaseTool
from typing import Type, List, Dict
from pydantic import BaseModel, Field
from duckduckgo_search import DDGS
import json


class ProductSearchInput(BaseModel):
    """Input schema for product search"""
    query: str = Field(..., description="Product name or description to search for")
    retailer: str = Field(..., description="Retailer to search: amazon, walmart, or target")


class ProductSearchTool(BaseTool):
    name: str = "Product Search Tool"
    description: str = "Search for products on Amazon, Walmart, or Target and return product details with links"
    args_schema: Type[BaseModel] = ProductSearchInput
    
    def _run(self, query: str, retailer: str) -> str:
        """Execute product search"""
        
        # Map retailer to domain
        retailer_domains = {
            'amazon': 'amazon.com',
            'walmart': 'walmart.com',
            'target': 'target.com'
        }
        
        if retailer.lower() not in retailer_domains:
            return json.dumps({"error": f"Invalid retailer: {retailer}"})
        
        domain = retailer_domains[retailer.lower()]
        results = []
        
        try:
            with DDGS() as ddgs:
                search_query = f"site:{domain} {query}"
                for r in ddgs.text(search_query, max_results=5):
                    if domain in r['href']:
                        results.append({
                            'retailer': retailer.title(),
                            'title': r['title'],
                            'link': r['href'],
                            'description': r['body'][:200]
                        })
        except Exception as e:
            return json.dumps({"error": str(e)})
        
        return json.dumps(results, indent=2)


class MultiRetailerSearchInput(BaseModel):
    """Input schema for multi-retailer search"""
    query: str = Field(..., description="Product name or description to search for")


class MultiRetailerSearchTool(BaseTool):
    name: str = "Multi-Retailer Search Tool"
    description: str = "Search for a product across Amazon, Walmart, and Target simultaneously"
    args_schema: Type[BaseModel] = MultiRetailerSearchInput
    
    def _run(self, query: str) -> str:
        """Execute search across all retailers"""
        
        all_results = {
            'query': query,
            'results': {
                'amazon': [],
                'walmart': [],
                'target': []
            }
        }
        
        retailers = {
            'amazon': 'amazon.com',
            'walmart': 'walmart.com',
            'target': 'target.com'
        }
        
        for retailer, domain in retailers.items():
            try:
                with DDGS() as ddgs:
                    search_query = f"site:{domain} {query}"
                    for r in ddgs.text(search_query, max_results=3):
                        if domain in r['href']:
                            all_results['results'][retailer].append({
                                'title': r['title'],
                                'link': r['href'],
                                'description': r['body'][:150]
                            })
            except Exception as e:
                all_results['results'][retailer].append({
                    'error': str(e)
                })
        
        return json.dumps(all_results, indent=2)


class ImageAnalysisTool(BaseTool):
    name: str = "Image Analysis Tool"
    description: str = "Analyze an image to extract product information"
    
    def _run(self, image_path: str) -> str:
        """Analyze image and extract products"""
        import base64
        import requests
        
        try:
            # Read and encode image
            with open(image_path, 'rb') as f:
                image_data = base64.b64encode(f.read()).decode('utf-8')
            
            # Call Ollama vision API
            response = requests.post(
                'http://localhost:11434/api/generate',
                json={
                    'model': 'llama3.2-vision:latest',
                    'prompt': '''Analyze this decoration/interior design image carefully and list ALL visible products.

For each product, provide:
1. Product type/name
2. Detailed description (color, material, style)
3. Approximate size or dimensions if discernible
4. Any distinctive features

Be thorough and identify at least 5-10 items if visible.''',
                    'images': [image_data],
                    'stream': False
                },
                timeout=60
            )
            
            if response.status_code == 200:
                return response.json()['response']
            else:
                return f"Error analyzing image: Status {response.status_code}"
        
        except Exception as e:
            return f"Error: {str(e)}"
