"""
Advanced Web Scraper with AI Integration
Extracts web content, processes it through AI API, and provides formatted output
Supports OpenAI, Ollama (free local AI), and basic processing
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.progress import track
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import time
from docx import Document
from urllib.parse import urljoin, urlparse
import re

# Load environment variables
load_dotenv()

import requests
from bs4 import BeautifulSoup
import pandas as pd
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.panel import Panel
from rich.progress import track
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import time
from docx import Document
from urllib.parse import urljoin, urlparse
import re

# Load environment variables
load_dotenv()

class WebScraper:
    def __init__(self):
        self.console = Console()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Initialize OpenAI client (you can replace with other APIs)
        self.ai_client = None
        if os.getenv('OPENAI_API_KEY'):
            self.ai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    def scrape_website(self, url):
        """Scrape content from a website"""
        try:
            self.console.print(f"[blue]Scraping: {url}[/blue]")
            
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Extract main content
            content = {
                'title': self.extract_title(soup),
                'text': self.extract_text(soup),
                'links': self.extract_links(soup, url),
                'images': self.extract_images(soup, url),
                'meta_description': self.extract_meta_description(soup),
                'headings': self.extract_headings(soup)
            }
            
            return content
            
        except requests.RequestException as e:
            self.console.print(f"[red]Error scraping {url}: {str(e)}[/red]")
            return None
    
    def extract_title(self, soup):
        """Extract page title"""
        title_tag = soup.find('title')
        return title_tag.get_text().strip() if title_tag else "No title found"
    
    def extract_text(self, soup):
        """Extract main text content"""
        # Try to find main content areas
        main_content = soup.find('main') or soup.find('article') or soup.find('div', class_=re.compile(r'content|main|body'))
        
        if main_content:
            text = main_content.get_text()
        else:
            text = soup.get_text()
        
        # Clean up text
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text[:5000]  # Limit to first 5000 characters
    
    def extract_links(self, soup, base_url):
        """Extract all links from the page"""
        links = []
        for link in soup.find_all('a', href=True):
            url = urljoin(base_url, link['href'])
            text = link.get_text().strip()
            if text:
                links.append({'url': url, 'text': text})
        return links[:20]  # Limit to first 20 links
    
    def extract_images(self, soup, base_url):
        """Extract image information"""
        images = []
        for img in soup.find_all('img', src=True):
            url = urljoin(base_url, img['src'])
            alt = img.get('alt', '')
            images.append({'url': url, 'alt': alt})
        return images[:10]  # Limit to first 10 images
    
    def extract_meta_description(self, soup):
        """Extract meta description"""
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        return meta_desc.get('content', '') if meta_desc else ''
    
    def extract_headings(self, soup):
        """Extract all headings"""
        headings = []
        for i in range(1, 7):
            for heading in soup.find_all(f'h{i}'):
                headings.append({
                    'level': i,
                    'text': heading.get_text().strip()
                })
        return headings[:15]  # Limit to first 15 headings
    
    def process_with_ai(self, content, user_query):
        """Process content with AI API - tries multiple providers"""
        
        # Try OpenAI first
        if self.ai_client:
            try:
                prompt = f"""
                Analyze the following web content and extract information based on this user query: "{user_query}"
                
                Content:
                Title: {content['title']}
                Text: {content['text']}
                Meta Description: {content['meta_description']}
                
                Please provide a structured response with relevant information that answers the user's query.
                Focus on factual information and organize it clearly.
                """
                
                response = self.ai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant that analyzes web content and extracts relevant information based on user queries."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=1000,
                    temperature=0.3
                )
                
                return f"[OpenAI] {response.choices[0].message.content}"
                
            except Exception as e:
                self.console.print(f"[red]OpenAI API Error: {str(e)}[/red]")
                self.console.print("[yellow]Trying free local AI (Ollama)...[/yellow]")
        
        # Try Ollama (free local AI)
        try:
            ollama_result = self._try_ollama(content, user_query)
            if ollama_result and not ollama_result.startswith(('Ollama not', 'Ollama error')):
                return f"[Ollama AI] {ollama_result}"
        except Exception as e:
            self.console.print(f"[yellow]Ollama failed: {str(e)}[/yellow]")
        
        # Fallback to basic processing
        self.console.print("[yellow]Using basic text analysis (no AI).[/yellow]")
        return f"[Basic Analysis] {self.basic_processing(content, user_query)}"
    
    def _try_ollama(self, content, user_query):
        """Try Ollama local AI"""
        try:
            url = "http://localhost:11434/api/generate"
            
            content_text = f"Title: {content['title']}\nText: {content['text'][:2000]}\nMeta: {content['meta_description']}"
            
            prompt = f"""
            Content: {content_text}
            
            Question: {user_query}
            
            Please provide a concise, informative answer based on the content above.
            """
            
            payload = {
                "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            }
            
            response = requests.post(url, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return result.get('response', 'No response from Ollama')
            else:
                return f"Ollama error: {response.status_code}"
                
        except requests.exceptions.ConnectionError:
            return "Ollama not running. Start with: ollama serve"
        except Exception as e:
            return f"Ollama failed: {str(e)}"
    
    def basic_processing(self, content, user_query):
        """Basic processing without AI"""
        query_keywords = user_query.lower().split()
        text = content['text'].lower()
        
        relevant_sentences = []
        sentences = content['text'].split('.')
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in query_keywords):
                relevant_sentences.append(sentence.strip())
        
        if relevant_sentences:
            return "Relevant information found:\n" + "\n".join(relevant_sentences[:5])
        else:
            return f"Basic information:\nTitle: {content['title']}\nDescription: {content['meta_description']}"
    
    def display_table(self, data, title="Scraped Information"):
        """Display data in a rich table format"""
        table = Table(title=title, show_header=True, header_style="bold magenta")
        
        if isinstance(data, dict):
            table.add_column("Property", style="cyan")
            table.add_column("Value", style="green")
            
            for key, value in data.items():
                if isinstance(value, list):
                    value = f"{len(value)} items"
                elif isinstance(value, str) and len(value) > 100:
                    value = value[:100] + "..."
                table.add_row(str(key), str(value))
        
        self.console.print(table)
    
    def save_to_document(self, data, filename="scraped_data.docx"):
        """Save data to a Word document"""
        doc = Document()
        doc.add_heading('Web Scraping Results', 0)
        
        if isinstance(data, dict):
            for key, value in data.items():
                doc.add_heading(str(key).title(), level=1)
                if isinstance(value, list):
                    for item in value:
                        if isinstance(item, dict):
                            for k, v in item.items():
                                doc.add_paragraph(f"{k}: {v}")
                        else:
                            doc.add_paragraph(str(item))
                else:
                    doc.add_paragraph(str(value))
        else:
            doc.add_paragraph(str(data))
        
        doc.save(filename)
        self.console.print(f"[green]Data saved to {filename}[/green]")
    
    def save_to_csv(self, data, filename="scraped_data.csv"):
        """Save data to CSV format"""
        if isinstance(data, dict):
            # Flatten the dictionary for CSV
            flattened_data = []
            for key, value in data.items():
                if isinstance(value, list):
                    for i, item in enumerate(value):
                        if isinstance(item, dict):
                            for k, v in item.items():
                                flattened_data.append({
                                    'category': key,
                                    'index': i,
                                    'property': k,
                                    'value': v
                                })
                        else:
                            flattened_data.append({
                                'category': key,
                                'index': i,
                                'property': 'value',
                                'value': item
                            })
                else:
                    flattened_data.append({
                        'category': key,
                        'index': 0,
                        'property': 'value',
                        'value': value
                    })
            
            df = pd.DataFrame(flattened_data)
            df.to_csv(filename, index=False)
            self.console.print(f"[green]Data saved to {filename}[/green]")
    
    def run(self):
        """Main application loop"""
        self.console.print(Panel.fit(
            "[bold blue]🕷️  Advanced Web Scraper[/bold blue]\n"
            "Extract information from websites and get AI-powered insights",
            border_style="blue"
        ))
        
        while True:
            # Get URL from user
            url = Prompt.ask("\n[cyan]Enter the URL to scrape (or 'quit' to exit)[/cyan]")
            
            if url.lower() == 'quit':
                break
            
            # Validate URL
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            # Scrape the website
            content = self.scrape_website(url)
            
            if not content:
                continue
            
            # Show basic scraped data
            self.console.print("\n[green]✅ Scraping completed![/green]")
            self.display_table(content, f"Basic Information from {url}")
            
            # Ask what kind of information the user wants
            user_query = Prompt.ask(
                "\n[cyan]What specific information are you looking for? "
                "(e.g., 'contact information', 'pricing', 'product details', 'company info')[/cyan]"
            )
            
            # Process with AI
            self.console.print("\n[blue]🤖 Processing with AI...[/blue]")
            processed_info = self.process_with_ai(content, user_query)
            
            # Display processed information
            self.console.print(Panel(
                processed_info,
                title=f"AI Analysis: {user_query}",
                border_style="green"
            ))
            
            # Ask for output format
            output_choice = Prompt.ask(
                "\n[cyan]How would you like to save the results?[/cyan]",
                choices=["table", "document", "csv", "none"],
                default="none"
            )
            
            if output_choice == "table":
                self.display_table(content, f"Detailed Results for: {user_query}")
            elif output_choice == "document":
                filename = Prompt.ask("Enter filename for Word document", default="scraped_data.docx")
                combined_data = {
                    'url': url,
                    'query': user_query,
                    'ai_analysis': processed_info,
                    **content
                }
                self.save_to_document(combined_data, filename)
            elif output_choice == "csv":
                filename = Prompt.ask("Enter filename for CSV", default="scraped_data.csv")
                self.save_to_csv(content, filename)
            
            # Ask if user wants to continue
            if not Confirm.ask("\n[cyan]Do you want to scrape another website?[/cyan]"):
                break
        
        self.console.print("\n[green]Thank you for using the Advanced Web Scraper! 🚀[/green]")

if __name__ == "__main__":
    scraper = WebScraper()
    scraper.run()
