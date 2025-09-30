"""
Example usage of the web scraper
Demonstrates core functionality and AI integration
"""

from web_scraper import WebScraper
from advanced_scraper import ContentAnalyzer
import json

def example_basic_scraping():
    """Example of basic web scraping with AI"""
    print("=== Web Scraping with AI Example ===")
    
    scraper = WebScraper()
    
    # Example website
    url = "https://en.wikipedia.org/wiki/Artificial_intelligence"
    
    print(f"Scraping: {url}")
    content = scraper.scrape_website(url)
    
    if content:
        print("✅ Scraping successful!")
        print(f"Title: {content['title']}")
        print(f"Text length: {len(content['text'])} characters")
        print(f"Number of links: {len(content['links'])}")
        
        # Test AI analysis
        queries = [
            "What is artificial intelligence?",
            "What are the main applications of AI?",
            "What are the concerns about AI?"
        ]
        
        for query in queries:
            print(f"\n--- Query: {query} ---")
            analysis = scraper.process_with_ai(content, query)
            print(analysis[:300] + "..." if len(analysis) > 300 else analysis)
            print("-" * 50)
        
    else:
        print("❌ Scraping failed")

def example_comprehensive_analysis():
    """Example of comprehensive content analysis"""
    print("\n=== Comprehensive Analysis Example ===")
    
    analyzer = ContentAnalyzer()
    
    # Example website
    url = "https://httpbin.org/html"
    
    print(f"Analyzing: {url}")
    analysis = analyzer.comprehensive_analysis(url)
    
    if 'error' not in analysis:
        print("✅ Analysis successful!")
        print(f"Basic info: {analysis['basic_info']}")
        print(f"Contact info: {len(analysis['contact_info']['emails'])} emails found")
        print(f"Sentiment: {analysis['sentiment']['sentiment']}")
        
        # Save results
        analyzer.save_analysis_to_json(analysis, "comprehensive_analysis.json")
        print("📄 Results saved to comprehensive_analysis.json")
        
    else:
        print(f"❌ Analysis failed: {analysis['error']}")

def example_contact_extraction():
    """Example of extracting contact information"""
    print("\n=== Contact Information Extraction ===")
    
    scraper = ContentAnalyzer()
    
    # Sample text with contact info
    sample_text = """
    Contact us at info@example.com or call (555) 123-4567.
    Our office is at 123 Main Street, New York, NY.
    Follow us on social media: facebook.com/company
    """
    
    contact_info = scraper.extract_contact_info(sample_text)
    
    print("📧 Emails:", contact_info['emails'])
    print("📞 Phones:", contact_info['phones'])
    print("📍 Addresses:", contact_info['addresses'])

def main():
    """Run key examples"""
    print("🕷️ Web Scraper Examples\n")
    
    try:
        # Basic scraping with AI
        example_basic_scraping()
        
        # Comprehensive analysis
        example_comprehensive_analysis()
        
        # Contact extraction
        example_contact_extraction()
        
        print("\n🎉 Examples completed!")
        print("\nTo run the interactive scraper:")
        print("  python web_scraper.py")
        print("\nTo run the GUI version:")
        print("  python gui_scraper.py")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure all dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
