"""
Configuration settings for the web scraper
"""

import os
from dataclasses import dataclass
from typing import Dict, List

@dataclass
class ScrapingConfig:
    """Configuration for web scraping"""
    
    # Request settings
    timeout: int = 10
    max_retries: int = 3
    delay_between_requests: float = 1.0
    
    # Content limits
    max_text_length: int = 5000
    max_links: int = 20
    max_images: int = 10
    max_headings: int = 15
    
    # User agent
    user_agent: str = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    
    # AI settings
    ai_model: str = "gpt-3.5-turbo"
    ai_max_tokens: int = 1000
    ai_temperature: float = 0.3
    
    # Selenium settings
    selenium_headless: bool = True
    selenium_wait_timeout: int = 10
    
    # Output settings
    default_output_format: str = "json"
    save_raw_html: bool = False
    
    @classmethod
    def from_env(cls):
        """Create config from environment variables"""
        return cls(
            timeout=int(os.getenv('SCRAPER_TIMEOUT', 10)),
            max_retries=int(os.getenv('SCRAPER_MAX_RETRIES', 3)),
            delay_between_requests=float(os.getenv('SCRAPER_DELAY', 1.0)),
            max_text_length=int(os.getenv('SCRAPER_MAX_TEXT', 5000)),
            user_agent=os.getenv('SCRAPER_USER_AGENT', cls.user_agent),
            ai_model=os.getenv('AI_MODEL', 'gpt-3.5-turbo'),
            ai_max_tokens=int(os.getenv('AI_MAX_TOKENS', 1000)),
            selenium_headless=os.getenv('SELENIUM_HEADLESS', 'true').lower() == 'true',
        )

# Common query templates for different types of information
QUERY_TEMPLATES = {
    'contact': [
        'contact information',
        'email addresses',
        'phone numbers',
        'business address',
        'location details'
    ],
    'pricing': [
        'pricing information',
        'cost details',
        'subscription plans',
        'price list',
        'payment options'
    ],
    'products': [
        'product details',
        'product specifications',
        'features and benefits',
        'product catalog',
        'service offerings'
    ],
    'company': [
        'company information',
        'about us',
        'team members',
        'company history',
        'mission and vision'
    ],
    'news': [
        'latest news',
        'recent updates',
        'blog posts',
        'announcements',
        'press releases'
    ],
    'social': [
        'social media links',
        'social profiles',
        'social networks',
        'community links'
    ]
}

# Common selectors for different types of content
CONTENT_SELECTORS = {
    'main_content': [
        'main',
        'article',
        '.content',
        '.main-content',
        '#content',
        '.post-content',
        '.entry-content'
    ],
    'navigation': [
        'nav',
        '.navigation',
        '.nav',
        '.menu',
        '#navigation'
    ],
    'sidebar': [
        '.sidebar',
        '.side-content',
        'aside',
        '.widget-area'
    ],
    'footer': [
        'footer',
        '.footer',
        '#footer',
        '.site-footer'
    ]
}

# Patterns for extracting specific information
EXTRACTION_PATTERNS = {
    'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    'phone_us': r'\b\d{3}-\d{3}-\d{4}\b|\b\(\d{3}\)\s*\d{3}-\d{4}\b',
    'phone_international': r'\+\d{1,3}\s*\d{3,4}\s*\d{3,4}\s*\d{3,4}',
    'url': r'https?://(?:[-\w.])+(?:\:[0-9]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?',
    'price_usd': r'\$[\d,]+\.?\d*',
    'price_eur': r'€[\d,]+\.?\d*',
    'price_gbp': r'£[\d,]+\.?\d*'
}

# Social media domains
SOCIAL_MEDIA_DOMAINS = {
    'facebook': ['facebook.com', 'fb.com', 'fb.me'],
    'twitter': ['twitter.com', 't.co', 'x.com'],
    'linkedin': ['linkedin.com', 'lnkd.in'],
    'instagram': ['instagram.com', 'instagr.am'],
    'youtube': ['youtube.com', 'youtu.be'],
    'tiktok': ['tiktok.com'],
    'pinterest': ['pinterest.com', 'pin.it'],
    'snapchat': ['snapchat.com'],
    'reddit': ['reddit.com', 'redd.it'],
    'github': ['github.com'],
    'telegram': ['t.me', 'telegram.me'],
    'whatsapp': ['wa.me', 'whatsapp.com']
}

# Default headers for requests
DEFAULT_HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

# File extensions for different output formats
OUTPUT_FORMATS = {
    'json': '.json',
    'csv': '.csv',
    'docx': '.docx',
    'txt': '.txt',
    'html': '.html',
    'pdf': '.pdf'
}

# Error messages
ERROR_MESSAGES = {
    'invalid_url': 'Please provide a valid URL starting with http:// or https://',
    'connection_error': 'Failed to connect to the website. Please check the URL and try again.',
    'timeout_error': 'Request timed out. The website might be slow or unavailable.',
    'not_found': 'The requested page was not found (404 error).',
    'access_denied': 'Access denied. The website might be blocking automated requests.',
    'parsing_error': 'Failed to parse the website content.',
    'ai_error': 'AI processing failed. Using basic text processing instead.',
    'save_error': 'Failed to save the results to file.'
}
