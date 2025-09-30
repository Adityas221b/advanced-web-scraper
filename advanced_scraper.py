"""
Advanced Web Scraper with Multiple Data Sources
Supports different scraping strategies and data extraction methods
"""

import asyncio
import aiohttp
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import csv
from typing import Dict, List, Optional
import time
import requests

class AdvancedScraper:
    def __init__(self):
        self.chrome_options = Options()
        self.chrome_options.add_argument('--headless')
        self.chrome_options.add_argument('--no-sandbox')
        self.chrome_options.add_argument('--disable-dev-shm-usage')
        self.chrome_options.add_argument('--disable-gpu')
        
    def setup_selenium_driver(self):
        """Setup Selenium WebDriver for JavaScript-heavy sites"""
        try:
            driver = webdriver.Chrome(options=self.chrome_options)
            return driver
        except Exception as e:
            print(f"Error setting up Selenium: {e}")
            print("Make sure ChromeDriver is installed. You can install it with:")
            print("sudo apt-get install chromium-chromedriver")
            return None
    
    def scrape_with_selenium(self, url: str, wait_for_element: str = None) -> Dict:
        """Scrape JavaScript-rendered content using Selenium"""
        driver = self.setup_selenium_driver()
        if not driver:
            return {}
        
        try:
            driver.get(url)
            
            # Wait for specific element if provided
            if wait_for_element:
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, wait_for_element))
                )
            else:
                time.sleep(3)  # General wait
            
            # Extract content
            content = {
                'title': driver.title,
                'url': driver.current_url,
                'text': driver.find_element(By.TAG_NAME, 'body').text,
                'page_source': driver.page_source
            }
            
            # Extract specific elements
            try:
                headings = [h.text for h in driver.find_elements(By.CSS_SELECTOR, 'h1, h2, h3, h4, h5, h6')]
                content['headings'] = headings
            except:
                content['headings'] = []
            
            try:
                links = []
                for link in driver.find_elements(By.TAG_NAME, 'a'):
                    href = link.get_attribute('href')
                    text = link.text.strip()
                    if href and text:
                        links.append({'url': href, 'text': text})
                content['links'] = links
            except:
                content['links'] = []
            
            return content
            
        except Exception as e:
            print(f"Error scraping with Selenium: {e}")
            return {}
        finally:
            driver.quit()
    
    async def scrape_multiple_urls(self, urls: List[str]) -> List[Dict]:
        """Asynchronously scrape multiple URLs"""
        async def scrape_single_url(session, url):
            try:
                async with session.get(url) as response:
                    html = await response.text()
                    soup = BeautifulSoup(html, 'html.parser')
                    
                    return {
                        'url': url,
                        'title': soup.find('title').get_text() if soup.find('title') else '',
                        'text': soup.get_text()[:1000],  # Limit text
                        'status': response.status
                    }
            except Exception as e:
                return {'url': url, 'error': str(e), 'status': 'failed'}
        
        async with aiohttp.ClientSession() as session:
            tasks = [scrape_single_url(session, url) for url in urls]
            results = await asyncio.gather(*tasks)
            return results
    
    def extract_structured_data(self, soup) -> Dict:
        """Extract structured data like JSON-LD, microdata, etc."""
        structured_data = {}
        
        # JSON-LD
        json_ld_scripts = soup.find_all('script', type='application/ld+json')
        json_ld_data = []
        for script in json_ld_scripts:
            try:
                data = json.loads(script.string)
                json_ld_data.append(data)
            except:
                pass
        structured_data['json_ld'] = json_ld_data
        
        # Meta tags
        meta_tags = {}
        for meta in soup.find_all('meta'):
            name = meta.get('name') or meta.get('property')
            content = meta.get('content')
            if name and content:
                meta_tags[name] = content
        structured_data['meta_tags'] = meta_tags
        
        # Microdata
        microdata = []
        for item in soup.find_all(attrs={'itemtype': True}):
            item_data = {'type': item.get('itemtype'), 'properties': {}}
            for prop in item.find_all(attrs={'itemprop': True}):
                prop_name = prop.get('itemprop')
                prop_value = prop.get('content') or prop.get_text().strip()
                item_data['properties'][prop_name] = prop_value
            microdata.append(item_data)
        structured_data['microdata'] = microdata
        
        return structured_data
    
    def extract_contact_info(self, text: str) -> Dict:
        """Extract contact information using regex patterns"""
        import re
        
        contact_info = {}
        
        # Email patterns
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        contact_info['emails'] = list(set(emails))
        
        # Phone patterns
        phone_patterns = [
            r'\b\d{3}-\d{3}-\d{4}\b',  # 123-456-7890
            r'\b\(\d{3}\)\s*\d{3}-\d{4}\b',  # (123) 456-7890
            r'\b\d{3}\.\d{3}\.\d{4}\b',  # 123.456.7890
            r'\b\+\d{1,3}\s*\d{3,4}\s*\d{3,4}\s*\d{3,4}\b'  # International
        ]
        
        phones = []
        for pattern in phone_patterns:
            phones.extend(re.findall(pattern, text))
        contact_info['phones'] = list(set(phones))
        
        # Address patterns (basic)
        address_pattern = r'\b\d+\s+[A-Za-z\s]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr)\b'
        addresses = re.findall(address_pattern, text)
        contact_info['addresses'] = list(set(addresses))
        
        return contact_info
    
    def extract_social_media_links(self, soup, base_url: str) -> Dict:
        """Extract social media links"""
        social_platforms = {
            'facebook': ['facebook.com', 'fb.com'],
            'twitter': ['twitter.com', 't.co'],
            'linkedin': ['linkedin.com'],
            'instagram': ['instagram.com'],
            'youtube': ['youtube.com', 'youtu.be'],
            'tiktok': ['tiktok.com'],
            'pinterest': ['pinterest.com'],
            'snapchat': ['snapchat.com']
        }
        
        social_links = {}
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            for platform, domains in social_platforms.items():
                if any(domain in href for domain in domains):
                    if platform not in social_links:
                        social_links[platform] = []
                    social_links[platform].append(href)
        
        return social_links
    
    def extract_pricing_info(self, text: str) -> List[str]:
        """Extract pricing information"""
        import re
        
        # Price patterns
        price_patterns = [
            r'\$[\d,]+\.?\d*',  # $123.45, $1,000
            r'USD\s*[\d,]+\.?\d*',  # USD 123.45
            r'€[\d,]+\.?\d*',  # €123.45
            r'£[\d,]+\.?\d*',  # £123.45
            r'[\d,]+\.?\d*\s*(?:dollars?|USD|euros?|pounds?)',  # 123.45 dollars
        ]
        
        prices = []
        for pattern in price_patterns:
            prices.extend(re.findall(pattern, text, re.IGNORECASE))
        
        return list(set(prices))
    
    def analyze_content_sentiment(self, text: str) -> Dict:
        """Basic sentiment analysis (you can enhance with libraries like TextBlob)"""
        positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'best', 'love', 'awesome']
        negative_words = ['bad', 'terrible', 'awful', 'worst', 'hate', 'horrible', 'disappointing', 'poor']
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            sentiment = 'positive'
        elif negative_count > positive_count:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        return {
            'sentiment': sentiment,
            'positive_indicators': positive_count,
            'negative_indicators': negative_count
        }

# Example usage class
class ContentAnalyzer:
    def __init__(self):
        self.scraper = AdvancedScraper()
    
    def comprehensive_analysis(self, url: str) -> Dict:
        """Perform comprehensive content analysis"""
        from bs4 import BeautifulSoup
        import requests
        
        try:
            # Get page content
            response = requests.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            text = soup.get_text()
            
            # Perform various analyses
            analysis = {
                'url': url,
                'basic_info': {
                    'title': soup.find('title').get_text() if soup.find('title') else '',
                    'word_count': len(text.split()),
                    'character_count': len(text)
                },
                'structured_data': self.scraper.extract_structured_data(soup),
                'contact_info': self.scraper.extract_contact_info(text),
                'social_media': self.scraper.extract_social_media_links(soup, url),
                'pricing': self.scraper.extract_pricing_info(text),
                'sentiment': self.scraper.analyze_content_sentiment(text)
            }
            
            return analysis
            
        except Exception as e:
            return {'url': url, 'error': str(e)}
    
    def save_analysis_to_json(self, analysis: Dict, filename: str):
        """Save analysis results to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, indent=2, ensure_ascii=False)
        print(f"Analysis saved to {filename}")
    
    def save_analysis_to_csv(self, analysis: Dict, filename: str):
        """Save analysis results to CSV file"""
        # Flatten the nested dictionary for CSV
        flattened = []
        
        def flatten_dict(d, parent_key='', sep='_'):
            items = []
            for k, v in d.items():
                new_key = f"{parent_key}{sep}{k}" if parent_key else k
                if isinstance(v, dict):
                    items.extend(flatten_dict(v, new_key, sep=sep).items())
                elif isinstance(v, list):
                    items.append((new_key, '; '.join(map(str, v))))
                else:
                    items.append((new_key, v))
            return dict(items)
        
        flattened_data = flatten_dict(analysis)
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Property', 'Value'])
            for key, value in flattened_data.items():
                writer.writerow([key, value])
        
        print(f"Analysis saved to {filename}")

if __name__ == "__main__":
    # Example usage
    analyzer = ContentAnalyzer()
    
    # Example URL
    url = "https://example.com"
    
    print(f"Analyzing: {url}")
    analysis = analyzer.comprehensive_analysis(url)
    
    print("\nAnalysis Results:")
    print(json.dumps(analysis, indent=2))
    
    # Save results
    analyzer.save_analysis_to_json(analysis, "analysis_results.json")
    analyzer.save_analysis_to_csv(analysis, "analysis_results.csv")
