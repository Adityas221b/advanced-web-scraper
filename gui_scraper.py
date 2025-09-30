"""
GUI Web Scraper using tkinter
Simple graphical interface for the web scraper
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import threading
from web_scraper import WebScraper
import json

class WebScraperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Web Scraper")
        self.root.geometry("800x600")
        
        # Initialize the scraper
        self.scraper = WebScraper()
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # URL input
        ttk.Label(main_frame, text="URL to scrape:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=70)
        self.url_entry.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Query input
        ttk.Label(main_frame, text="What information are you looking for?").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.query_entry = ttk.Entry(main_frame, width=70)
        self.query_entry.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        
        self.scrape_button = ttk.Button(button_frame, text="Scrape Website", command=self.start_scraping)
        self.scrape_button.pack(side=tk.LEFT, padx=5)
        
        self.save_button = ttk.Button(button_frame, text="Save Results", command=self.save_results, state=tk.DISABLED)
        self.save_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(button_frame, text="Clear", command=self.clear_results)
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        # Results area
        ttk.Label(main_frame, text="Results:").grid(row=6, column=0, sticky=tk.W, pady=(20, 5))
        
        # Create notebook for tabbed results
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=7, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        # Raw data tab
        self.raw_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.raw_frame, text="Raw Data")
        
        self.raw_text = scrolledtext.ScrolledText(self.raw_frame, width=80, height=20)
        self.raw_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # AI Analysis tab
        self.ai_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.ai_frame, text="AI Analysis")
        
        self.ai_text = scrolledtext.ScrolledText(self.ai_frame, width=80, height=20)
        self.ai_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Summary tab
        self.summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.summary_frame, text="Summary")
        
        self.summary_text = scrolledtext.ScrolledText(self.summary_frame, width=80, height=20)
        self.summary_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(7, weight=1)
        
        # Store results
        self.current_results = None
        
    def start_scraping(self):
        url = self.url_entry.get().strip()
        query = self.query_entry.get().strip()
        
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return
        
        if not query:
            messagebox.showerror("Error", "Please enter what information you're looking for")
            return
        
        # Add https if not present
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Disable button and start progress
        self.scrape_button.config(state=tk.DISABLED)
        self.progress.start()
        
        # Run scraping in a separate thread
        thread = threading.Thread(target=self.scrape_website, args=(url, query))
        thread.daemon = True
        thread.start()
    
    def scrape_website(self, url, query):
        try:
            # Scrape the website
            content = self.scraper.scrape_website(url)
            
            if content:
                # Process with AI
                ai_analysis = self.scraper.process_with_ai(content, query)
                
                # Update GUI in main thread
                self.root.after(0, self.update_results, content, ai_analysis, query)
            else:
                self.root.after(0, self.scraping_error, "Failed to scrape website")
                
        except Exception as e:
            self.root.after(0, self.scraping_error, str(e))
    
    def update_results(self, content, ai_analysis, query):
        # Stop progress bar
        self.progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        self.save_button.config(state=tk.NORMAL)
        
        # Store results
        self.current_results = {
            'content': content,
            'ai_analysis': ai_analysis,
            'query': query,
            'url': self.url_entry.get()
        }
        
        # Clear previous results
        self.raw_text.delete(1.0, tk.END)
        self.ai_text.delete(1.0, tk.END)
        self.summary_text.delete(1.0, tk.END)
        
        # Display raw data
        raw_data = json.dumps(content, indent=2, ensure_ascii=False)
        self.raw_text.insert(tk.END, raw_data)
        
        # Display AI analysis
        self.ai_text.insert(tk.END, ai_analysis)
        
        # Display summary
        summary = f"URL: {self.current_results['url']}\n"
        summary += f"Query: {query}\n"
        summary += f"Title: {content.get('title', 'N/A')}\n"
        summary += f"Text Length: {len(content.get('text', ''))} characters\n"
        summary += f"Number of Links: {len(content.get('links', []))}\n"
        summary += f"Number of Images: {len(content.get('images', []))}\n"
        summary += f"Number of Headings: {len(content.get('headings', []))}\n"
        summary += f"\nMeta Description: {content.get('meta_description', 'N/A')}\n"
        
        if content.get('headings'):
            summary += "\nMain Headings:\n"
            for heading in content['headings'][:5]:
                summary += f"- {heading['text']}\n"
        
        self.summary_text.insert(tk.END, summary)
        
        messagebox.showinfo("Success", "Website scraped successfully!")
    
    def scraping_error(self, error_message):
        self.progress.stop()
        self.scrape_button.config(state=tk.NORMAL)
        messagebox.showerror("Scraping Error", f"Error: {error_message}")
    
    def save_results(self):
        if not self.current_results:
            messagebox.showerror("Error", "No results to save")
            return
        
        # Ask user for file format
        file_types = [
            ("JSON files", "*.json"),
            ("Word documents", "*.docx"),
            ("CSV files", "*.csv"),
            ("Text files", "*.txt")
        ]
        
        filename = filedialog.asksaveasfilename(
            title="Save results as...",
            filetypes=file_types,
            defaultextension=".json"
        )
        
        if filename:
            try:
                if filename.endswith('.json'):
                    with open(filename, 'w', encoding='utf-8') as f:
                        json.dump(self.current_results, f, indent=2, ensure_ascii=False)
                
                elif filename.endswith('.docx'):
                    self.scraper.save_to_document(self.current_results, filename)
                
                elif filename.endswith('.csv'):
                    self.scraper.save_to_csv(self.current_results['content'], filename)
                
                elif filename.endswith('.txt'):
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(f"URL: {self.current_results['url']}\n")
                        f.write(f"Query: {self.current_results['query']}\n\n")
                        f.write("AI Analysis:\n")
                        f.write(self.current_results['ai_analysis'])
                        f.write("\n\nRaw Data:\n")
                        f.write(json.dumps(self.current_results['content'], indent=2))
                
                messagebox.showinfo("Success", f"Results saved to {filename}")
                
            except Exception as e:
                messagebox.showerror("Save Error", f"Error saving file: {str(e)}")
    
    def clear_results(self):
        self.url_entry.delete(0, tk.END)
        self.query_entry.delete(0, tk.END)
        self.raw_text.delete(1.0, tk.END)
        self.ai_text.delete(1.0, tk.END)
        self.summary_text.delete(1.0, tk.END)
        self.current_results = None
        self.save_button.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = WebScraperGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
