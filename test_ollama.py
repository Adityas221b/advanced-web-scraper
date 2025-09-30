#!/usr/bin/env python3
"""
Simple test to verify Ollama integration
"""

def test_ollama_simple():
    print("🧪 Testing Ollama integration...")
    
    # Test 1: Check if Ollama is responding
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json()
            print("✅ Ollama is running!")
            print(f"Available models: {[m['name'] for m in models['models']]}")
        else:
            print("❌ Ollama not responding")
            return False
    except Exception as e:
        print(f"❌ Ollama connection failed: {e}")
        return False
    
    # Test 2: Test AI analysis with integrated scraper
    try:
        from web_scraper import WebScraper
        scraper = WebScraper()
        
        # Test with sample content
        sample_content = {
            'title': 'Test Article',
            'text': 'Artificial intelligence is transforming technology. Machine learning enables computers to learn from data.',
            'meta_description': 'About AI technology'
        }
        
        result = scraper._try_ollama(sample_content, "What is artificial intelligence?")
        print("✅ AI Response:")
        print(f"   {result}")
        return True
    except Exception as e:
        print(f"❌ AI test failed: {e}")
        return False

if __name__ == "__main__":
    success = test_ollama_simple()
    if success:
        print("\n🎉 Ollama is ready! Your web scraper has FREE AI!")
        print("\nTry running:")
        print("  python start.py")
        print("  python web_scraper.py")
    else:
        print("\n❌ Setup incomplete. Please check Ollama installation.")
