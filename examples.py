#!/usr/bin/env python3
"""
Example usage of the Decoration Product Finder CrewAI system
This demonstrates how to use the crew programmatically without the UI
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from crew_agents import DecorationFinderCrew, analyze_image_with_ollama
import json


def example_1_simple_analysis():
    """Example 1: Simple image analysis"""
    print("\n" + "="*60)
    print("Example 1: Simple Image Analysis")
    print("="*60 + "\n")
    
    # Path to your image
    image_path = "./uploads/sven-brandsma-YHUXjpmit8M-unsplash.jpg"
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"Error: Image not found at {image_path}")
        print("Please provide a valid image path")
        return
    
    # Analyze image directly
    print("Analyzing image with Ollama vision model...\n")
    result = analyze_image_with_ollama(image_path)
    print(result)


def example_2_full_crew():
    """Example 2: Full crew execution"""
    print("\n" + "="*60)
    print("Example 2: Full CrewAI Execution")
    print("="*60 + "\n")
    
    # Path to your image
    image_path = "./uploads/sven-brandsma-YHUXjpmit8M-unsplash.jpg"
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"Error: Image not found at {image_path}")
        print("Please provide a valid image path")
        return
    
    # Initialize crew
    print("Initializing CrewAI agents...\n")
    crew = DecorationFinderCrew(use_local_llm=True)
    
    # Run crew
    print("Running crew to analyze image and find products...\n")
    result = crew.run(image_path)
    
    print("\n" + "="*60)
    print("Results:")
    print("="*60 + "\n")
    print(result)


def example_3_custom_workflow():
    """Example 3: Custom workflow with individual functions"""
    print("\n" + "="*60)
    print("Example 3: Custom Workflow")
    print("="*60 + "\n")
    
    from crew_agents import search_amazon, search_walmart, search_target
    
    # Example product to search
    product_query = "modern grey sofa"
    
    print(f"Searching for: {product_query}\n")
    
    # Search each retailer
    print("Searching Amazon...")
    amazon_results = search_amazon(product_query, max_results=3)
    print(f"Found {len(amazon_results)} results\n")
    
    print("Searching Walmart...")
    walmart_results = search_walmart(product_query, max_results=3)
    print(f"Found {len(walmart_results)} results\n")
    
    print("Searching Target...")
    target_results = search_target(product_query, max_results=3)
    print(f"Found {len(target_results)} results\n")
    
    # Display results
    print("\n" + "-"*60)
    print("Amazon Results:")
    print("-"*60)
    for i, result in enumerate(amazon_results, 1):
        print(f"\n{i}. {result['title']}")
        print(f"   Link: {result['link']}")
    
    print("\n" + "-"*60)
    print("Walmart Results:")
    print("-"*60)
    for i, result in enumerate(walmart_results, 1):
        print(f"\n{i}. {result['title']}")
        print(f"   Link: {result['link']}")
    
    print("\n" + "-"*60)
    print("Target Results:")
    print("-"*60)
    for i, result in enumerate(target_results, 1):
        print(f"\n{i}. {result['title']}")
        print(f"   Link: {result['link']}")


def example_4_batch_processing():
    """Example 4: Batch process multiple images"""
    print("\n" + "="*60)
    print("Example 4: Batch Processing")
    print("="*60 + "\n")
    
    # List of images to process
    images = [
        "image1.jpg",
        "image2.jpg",
        "image3.jpg"
    ]
    
    # Initialize crew once
    crew = DecorationFinderCrew(use_local_llm=True)
    
    results = []
    for i, image_path in enumerate(images, 1):
        if not Path(image_path).exists():
            print(f"Skipping {image_path} (not found)")
            continue
        
        print(f"\nProcessing image {i}/{len(images)}: {image_path}")
        result = crew.run(image_path)
        results.append({
            'image': image_path,
            'result': result
        })
    
    # Save results
    output_file = "batch_results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n✓ Batch processing complete! Results saved to {output_file}")


def main():
    """Main function to run examples"""
    print("\n" + "="*70)
    print("Decoration Product Finder - Usage Examples")
    print("="*70)
    
    examples = {
        '1': ('Simple image analysis', example_1_simple_analysis),
        '2': ('Full CrewAI execution', example_2_full_crew),
        '3': ('Custom workflow', example_3_custom_workflow),
        '4': ('Batch processing', example_4_batch_processing),
    }
    
    print("\nAvailable examples:")
    for key, (description, _) in examples.items():
        print(f"  {key}. {description}")
    print("  q. Quit")
    
    while True:
        choice = input("\nSelect an example (1-4, q to quit): ").strip()
        
        if choice.lower() == 'q':
            print("\nGoodbye!")
            break
        
        if choice in examples:
            _, example_func = examples[choice]
            try:
                example_func()
            except KeyboardInterrupt:
                print("\n\nInterrupted by user")
            except Exception as e:
                print(f"\nError: {e}")
                import traceback
                traceback.print_exc()
        else:
            print("Invalid choice. Please select 1-4 or q.")


if __name__ == "__main__":
    main()
