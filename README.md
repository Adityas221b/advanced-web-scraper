# 🕷️ Advanced Web Scraper with AI

A powerful, intelligent web scraping tool that extracts content from websites and analyzes it using multiple AI providers including **free local AI** with Ollama.

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![AI](https://img.shields.io/badge/AI-OpenAI%20%7C%20Ollama-orange.svg)

## ✨ Features

🔥 **Core Capabilities:**
- Extract text, links, images, headings, and metadata from websites
- **Multiple AI providers** with automatic fallback
- Interactive CLI and GUI interfaces
- Export results in multiple formats (Word, CSV, JSON)
- Advanced content analysis and information extraction

🤖 **AI Integration:**
- **OpenAI GPT-3.5** - Advanced analysis (requires API key)
- **Ollama** - FREE local AI (no API key needed!)
- **Basic processing** - Always available fallback
- Smart error handling and automatic provider switching

📊 **Output Formats:**
- Rich formatted tables in terminal
- Microsoft Word documents (.docx)
- CSV spreadsheets
- JSON data files
- Text summaries

🔍 **Advanced Extraction:**
- Contact information (emails, phones, addresses)
- Social media links detection
- Pricing information extraction
- Sentiment analysis
- JavaScript-rendered content support (Selenium)

## 🚀 Quick Start

### Option 1: Easy Launcher
```bash
git clone https://github.com/yourusername/advanced-web-scraper.git
cd advanced-web-scraper
pip install -r requirements.txt
python start.py
```

### Option 2: Direct CLI
```bash
python web_scraper.py
```

### Option 3: GUI Interface
```bash
python gui_scraper.py
```

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/advanced-web-scraper.git
   cd advanced-web-scraper
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up AI (optional but recommended):**
   
   **Free Option - Ollama (Local AI):**
   ```bash
   # Install Ollama
   curl -fsSL https://ollama.ai/install.sh | sh
   
   # Start Ollama
   ollama serve &
   
   # Download a model
   ollama pull llama3.2:3b
   ```
   
   **Paid Option - OpenAI:**
   ```bash
   # Copy environment template
   cp .env.example .env
   
   # Edit .env and add your OpenAI API key
   # OPENAI_API_KEY=your_api_key_here
   ```

4. **Test the installation:**
   ```bash
   python test_ollama.py
   ```

## Usage

### Command Line Interface (Recommended)

Run the main scraper with an interactive interface:

```bash
python web_scraper.py
```

### GUI Interface

For a graphical interface:

```bash
python gui_scraper.py
```

### Advanced Scraper (Programmatic)

For advanced features and custom integration:

```python
from advanced_scraper import ContentAnalyzer

analyzer = ContentAnalyzer()
analysis = analyzer.comprehensive_analysis("https://example.com")
analyzer.save_analysis_to_json(analysis, "results.json")
```

### Running the Telekinesis Example

To see a complete scraping demo:

```bash
# Scrape Wikipedia telekinesis page
python scrape_telekinesis.py

# Analyze the scraped content
python analyze_telekinesis.py
```

This will generate:
- `telekinesis_scrape.json` - Raw extracted data
- `telekinesis_analysis.docx` - Formatted Word document
- Console output with detailed analysis

## Configuration

### API Keys (Optional but Recommended)

Add your OpenAI API key to `.env` file for AI-powered analysis:

```
OPENAI_API_KEY=your_api_key_here
```

Without an API key, the scraper will use basic text processing.

### Selenium Setup (For JavaScript-heavy sites)

For websites that require JavaScript rendering:

1. **Install ChromeDriver:**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install chromium-chromedriver
   
   # macOS
   brew install chromedriver
   
   # Windows
   # Download from https://chromedriver.chromium.org/
   ```

## File Structure

```
web scrapper/
├── start.py                    # 🚀 Quick launcher (run this first!)
├── web_scraper.py              # Main CLI scraper with AI integration
├── gui_scraper.py              # GUI interface
├── advanced_scraper.py         # Advanced scraping features
├── scrape_telekinesis.py       # Example: Wikipedia scraper
├── examples.py                 # Demo scripts
├── test_ollama.py              # Test AI integration
├── config.py                   # Configuration settings
├── requirements.txt            # Dependencies
├── .env                        # Your API keys (configured!)
├── .env.example               # Template for new setups
├── telekinesis_scrape.json    # Example output: Raw data
├── telekinesis_analysis.docx  # Example output: Formatted doc
└── README.md                  # This file
```

## AI Status: ✅ ACTIVE

Your scraper is configured with **multiple AI providers**:

1. **🤖 OpenAI GPT-3.5** - Will hit quota limits
2. **🆓 Ollama (llama3.2:3b)** - FREE local AI (currently active!)
3. **📝 Basic text processing** - Always available fallback

**Current AI Flow:**
OpenAI (fails due to quota) → Ollama (works!) → Basic processing

## Examples

### Basic Web Scraping

```bash
python web_scraper.py
```

Then enter:
- URL: `https://example.com`
- Query: `contact information`

### Real-World Example: Wikipedia Telekinesis Page

We've included a complete example of scraping the Wikipedia page on Telekinesis:

```bash
python scrape_telekinesis.py
```

This example demonstrates:
- Extracting 5000+ characters of content
- Processing 15 article headings
- Analyzing 20+ external links
- Generating comprehensive analysis
- Saving results in multiple formats (JSON, Word document)

**Results from the telekinesis example:**
- ✅ Successfully scraped full Wikipedia article
- 📊 Extracted scientific consensus: "No reliable evidence, regarded as pseudoscience"
- 🔍 Identified key researchers: Carl Sagan, Richard Feynman, James Randi
- 📝 Generated structured analysis with sentiment evaluation
- 💾 Saved comprehensive data to `telekinesis_scrape.json` and `telekinesis_analysis.docx`

### Extracting Specific Information

Common queries you can use:
- "contact information" - Extracts emails, phones, addresses
- "pricing information" - Finds prices and costs
- "product details" - Gets product specifications
- "company information" - Finds about us, team info
- "social media links" - Extracts social profiles
- "news and updates" - Gets latest news/blog posts
- "scientific evidence" - Finds research data and studies
- "historical background" - Extracts timeline and origins

### Output Formats

1. **Table Display** - Rich formatted table in terminal
2. **Word Document** - Professional document with all data
3. **CSV File** - Spreadsheet-compatible format
4. **JSON** - Machine-readable structured data

## Advanced Features

### Multiple URL Scraping

```python
from advanced_scraper import AdvancedScraper
import asyncio

scraper = AdvancedScraper()
urls = ["https://site1.com", "https://site2.com", "https://site3.com"]
results = asyncio.run(scraper.scrape_multiple_urls(urls))
```

### JavaScript-Rendered Content

```python
scraper = AdvancedScraper()
content = scraper.scrape_with_selenium("https://spa-website.com")
```

### Comprehensive Analysis

```python
from advanced_scraper import ContentAnalyzer

analyzer = ContentAnalyzer()
analysis = analyzer.comprehensive_analysis("https://example.com")

# Results include:
# - Basic info (title, word count)
# - Structured data (JSON-LD, microdata)
# - Contact information
# - Social media links
# - Pricing information
# - Sentiment analysis
```

### Real-World Wikipedia Example

The telekinesis scraping example shows advanced capabilities:

```python
# Extract key information from Wikipedia
from web_scraper import WebScraper

scraper = WebScraper()
content = scraper.scrape_website("https://en.wikipedia.org/wiki/Telekinesis")

# Analyze with specific queries
queries = [
    "scientific evidence and research",
    "historical background",
    "notable researchers and experiments"
]

for query in queries:
    analysis = scraper.process_with_ai(content, query)
    print(f"Analysis for '{query}': {analysis}")
```

## Supported Websites

✅ **Works well with:**
- News websites (BBC, CNN, Reuters)
- E-commerce sites (product pages)
- Corporate websites (company info)
- Blogs and personal sites
- Documentation sites
- **Wikipedia articles** (as demonstrated with telekinesis page)
- Academic and research pages

⚠️ **May have limitations with:**
- Heavy JavaScript SPAs (use Selenium mode)
- Sites with anti-bot protection
- Login-required content
- Rate-limited APIs

🎯 **Proven Examples:**
- ✅ Wikipedia articles - Full content extraction
- ✅ News articles - Headlines, content, metadata
- ✅ Corporate pages - Contact info, about sections
- ✅ Research papers - Abstracts, citations

## Troubleshooting

### Common Issues

1. **ChromeDriver not found:**
   ```bash
   sudo apt-get install chromium-chromedriver
   ```

2. **Permission denied:**
   ```bash
   chmod +x web_scraper.py
   ```

3. **Module not found:**
   ```bash
   pip install -r requirements.txt
   ```

4. **SSL Certificate errors:**
   Add `verify=False` to requests (not recommended for production)

### API Limitations

- OpenAI API has usage limits and costs
- Some websites may block automated requests
- Respect robots.txt and rate limits

## Legal and Ethical Considerations

⚖️ **Important Guidelines:**

1. **Check robots.txt** - Always respect website policies
2. **Rate limiting** - Don't overwhelm servers
3. **Terms of service** - Read and comply with website terms
4. **Personal data** - Be careful with personal information
5. **Commercial use** - Check licensing for business use

## Contributing

Feel free to contribute by:
- Adding new extraction methods
- Improving AI analysis
- Supporting more output formats
- Adding new APIs
- Fixing bugs

## License

This project is for educational and personal use. Please respect website terms of service and applicable laws.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review error messages carefully
3. Ensure all dependencies are installed
4. Test with simple websites first

## Future Enhancements

🚀 **Planned features:**
- More AI providers (Anthropic, Google AI)
- Database storage options
- Scheduled scraping
- Email notifications
- REST API interface
- Docker containerization
- More output formats (PDF, Excel)

## Quick Demo

**🚀 FASTEST START:**

```bash
cd "/home/bitreaper/Documents/web scrapper"
python start.py
```

**Or try the CLI directly:**

```bash
python web_scraper.py
```

**What you'll experience:**
- Smart AI analysis with Ollama (completely free!)
- Professional output formats (Word docs, CSV, JSON)
- Real-time scraping of any website
- Contact info and pricing extraction

**Example session:**
1. Enter URL: `https://en.wikipedia.org/wiki/Artificial_intelligence`
2. Ask: `What are the main applications of AI?`
3. Get intelligent AI response from Ollama
4. Export results to Word document

**Current AI Status:** ✅ Ollama active and working!

---

**Happy Scraping! 🕷️**
