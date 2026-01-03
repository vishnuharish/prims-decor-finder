import os
import base64
from crewai import Agent, Task, Crew, Process
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from typing import List, Dict
import json
import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import re


class DecorationFinderCrew:
    """
    CrewAI implementation for finding decoration products from images
    """
    
    def __init__(self, vision_model: str = "llama3.2-vision:11b", 
                 text_model: str = "llama3.2:3b",
                 ollama_base_url: str = "http://localhost:11434"):
        """
        Initialize the crew with vision and text models
        """
        self.vision_model = vision_model
        self.text_model = text_model
        self.ollama_base_url = ollama_base_url
        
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
    
    def search_products_online(self, product_name: str, max_results: int = 5) -> List[Dict]:
        """
        Search for products across multiple e-commerce platforms
        """
        results = []
        
        # Search queries for different platforms
        queries = [
            f"{product_name} site:amazon.com",
            f"{product_name} site:target.com",
            f"{product_name} site:walmart.com"
        ]
        
        try:
            with DDGS() as ddgs:
                for query in queries:
                    try:
                        search_results = list(ddgs.text(query, max_results=3))
                        for result in search_results:
                            # Extract platform from URL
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
        except Exception as e:
            print(f"Search error: {str(e)}")
        
        return results[:max_results]
    
    def create_agents(self, image_path: str):
        """Create the agents for the crew"""
        
        # Agent 1: Image Analyzer - Extracts products from image
        image_analyzer = Agent(
            role='Image Analysis Specialist',
            goal='Analyze decoration images and identify all visible products and items',
            backstory="""You are an expert in computer vision and interior design. 
            Your specialty is identifying furniture, decor items, and accessories in images.
            You can spot even the smallest details and categorize items accurately.""",
            verbose=True,
            allow_delegation=False,
            llm=self.vision_llm
        )
        
        # Agent 2: Scene Describer - Describes the overall scene
        scene_describer = Agent(
            role='Interior Design Scene Analyst',
            goal='Provide detailed descriptions of decoration scenes and styling contexts',
            backstory="""You are an interior designer with years of experience in 
            analyzing and describing room layouts, color schemes, and decor styles.
            You understand how different elements work together to create ambiance.""",
            verbose=True,
            allow_delegation=False,
            llm=self.vision_llm
        )
        
        # Agent 3: Product Searcher - Searches products online
        product_searcher = Agent(
            role='E-commerce Product Research Specialist',
            goal='Find the best deals for products across Amazon, Target, and Walmart',
            backstory="""You are a shopping expert who excels at finding products 
            online and comparing prices across different retailers. You know how to 
            search effectively and identify the best deals for customers.""",
            verbose=True,
            allow_delegation=False,
            llm=self.text_llm
        )
        
        # Agent 4: Pipeline Manager - Coordinates the workflow
        pipeline_manager = Agent(
            role='Workflow Coordination Manager',
            goal='Orchestrate the entire product finding pipeline and ensure quality results',
            backstory="""You are a project manager who specializes in coordinating 
            complex workflows. You ensure all agents work together efficiently and 
            deliver comprehensive, well-organized results.""",
            verbose=True,
            allow_delegation=True,
            llm=self.text_llm
        )
        
        return image_analyzer, scene_describer, product_searcher, pipeline_manager
    
    def create_tasks(self, image_path: str, image_analyzer, scene_describer, 
                     product_searcher, pipeline_manager):
        """Create tasks for each agent"""
        
        # Encode image
        image_base64 = self.encode_image(image_path)
        
        # Task 1: Extract products from image
        extract_products_task = Task(
            description=f"""Analyze the provided decoration image and identify ALL visible products.
            
            For each product, provide:
            1. Product type (e.g., lamp, vase, cushion, rug, chair, etc.)
            2. Color and material if visible
            3. Approximate style (modern, vintage, bohemian, etc.)
            4. Size category (small, medium, large)
            
            Image data: [Image embedded - analyze the decoration scene]
            
            List each product on a new line with format:
            - [Product type]: [description with color, material, style]
            
            Be thorough and identify at least 5-10 distinct items if present.""",
            agent=image_analyzer,
            expected_output="""A detailed list of all identified products in the format:
            - Product 1: description
            - Product 2: description
            etc."""
        )
        
        # Task 2: Describe the scene
        describe_scene_task = Task(
            description=f"""Analyze the decoration image and provide a comprehensive scene description.
            
            Include:
            1. Overall room type and style
            2. Color palette and mood
            3. Key focal points
            4. Design theme or aesthetic
            
            Image data: [Image embedded - analyze the decoration scene]
            
            Provide a 2-3 paragraph description that captures the essence of the space.""",
            agent=scene_describer,
            expected_output="A detailed 2-3 paragraph description of the decoration scene"
        )
        
        # Task 3: Search products online
        search_products_task = Task(
            description="""Based on the identified products from the image analysis, 
            search for each product on Amazon, Target, and Walmart.
            
            For each product:
            1. Create appropriate search queries
            2. Find at least 2-3 results per platform if available
            3. Extract product titles, links, and brief descriptions
            
            Use the context from previous tasks to understand what products to search for.
            
            Return results in a structured format showing:
            - Product name
            - Platform (Amazon/Target/Walmart)
            - Product title
            - Link
            - Brief description""",
            agent=product_searcher,
            expected_output="""A structured list of found products with:
            Product: [name]
            - Platform: [platform name]
              Title: [product title]
              Link: [URL]
              Description: [brief description]""",
            context=[extract_products_task]
        )
        
        # Task 4: Coordinate and compile results
        compile_results_task = Task(
            description="""Compile all findings into a comprehensive, organized report.
            
            Create a final JSON structure with:
            1. Scene description
            2. List of identified products
            3. Search results for each product organized by platform
            4. Summary of findings
            
            Ensure the output is well-structured and easy to read.""",
            agent=pipeline_manager,
            expected_output="""A comprehensive JSON report containing:
            {
              "scene_description": "...",
              "identified_products": [...],
              "product_search_results": [...],
              "summary": "..."
            }""",
            context=[extract_products_task, describe_scene_task, search_products_task]
        )
        
        return [extract_products_task, describe_scene_task, 
                search_products_task, compile_results_task]
    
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
            
            print(f"🔍 Searching for {len(products)} products online...\n")
            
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
                "total_links_found": len(all_results)
            }
            
            return final_result
            
        except Exception as e:
            return {"error": str(e), "details": "Failed to execute the crew workflow"}
