#!/usr/bin/env python3
"""
Script to scrape the Wikipedia Telekinesis page
"""

from web_scraper import WebScraper
from rich.console import Console
import json

def scrape_telekinesis():
    console = Console()
    scraper = WebScraper()
    
    url = 'https://en.wikipedia.org/wiki/Telekinesis'
    console.print(f'[blue]Scraping Wikipedia page: {url}[/blue]')
    
    # Scrape the content
    content = scraper.scrape_website(url)
    
    if content:
        console.print('[green]✅ Scraping successful![/green]')
        
        # Display basic info
        print(f'\nTitle: {content["title"]}')
        print(f'Meta Description: {content["meta_description"]}')
        print(f'Text Length: {len(content["text"])} characters')
        print(f'Number of Links: {len(content["links"])}')
        print(f'Number of Images: {len(content["images"])}')
        print(f'Number of Headings: {len(content["headings"])}')
        
        # Show first few headings
        print('\nMain Headings:')
        for i, heading in enumerate(content['headings'][:10]):
            print(f'{i+1}. H{heading["level"]}: {heading["text"]}')
        
        # Show a sample of the text
        print(f'\nFirst 500 characters of content:')
        print(content['text'][:500] + '...')
        
        # Process with AI for specific information
        queries = [
            'scientific evidence and research about telekinesis',
            'historical background and origins',
            'notable researchers and experiments'
        ]
        
        for query in queries:
            print(f'\n--- Analysis: {query} ---')
            analysis = scraper.process_with_ai(content, query)
            print(analysis)
            print('-' * 50)
        
        # Save to file
        with open('telekinesis_scrape.json', 'w', encoding='utf-8') as f:
            json.dump(content, f, indent=2, ensure_ascii=False)
        
        console.print('[green]📄 Results saved to telekinesis_scrape.json[/green]')
        
        # Create a summary document
        scraper.save_to_document({
            'url': url,
            'analysis_queries': queries,
            **content
        }, 'telekinesis_analysis.docx')
        
        console.print('[green]📄 Analysis saved to telekinesis_analysis.docx[/green]')
        
    else:
        console.print('[red]❌ Scraping failed[/red]')

if __name__ == "__main__":
    scrape_telekinesis()
