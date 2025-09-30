#!/usr/bin/env python3
"""
Quick start launcher for the web scraper
"""

import sys
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

def main():
    console = Console()
    
    console.print(Panel.fit(
        "[bold blue]🕷️ Advanced Web Scraper[/bold blue]\n"
        "✅ OpenAI API (with quota limits)\n"
        "✅ Ollama AI (FREE local AI - active!)\n"
        "✅ Basic text processing (always works)\n\n"
        "Choose your interface:",
        border_style="blue"
    ))
    
    choice = Prompt.ask(
        "\n[cyan]Select an option[/cyan]",
        choices=["cli", "gui", "demo", "help"],
        default="cli"
    )
    
    if choice == "cli":
        console.print("\n[green]🚀 Starting CLI interface...[/green]")
        os.system(f'"{sys.executable}" web_scraper.py')
    
    elif choice == "gui":
        console.print("\n[green]🖥️ Starting GUI interface...[/green]")
        try:
            os.system(f'"{sys.executable}" gui_scraper.py')
        except Exception as e:
            console.print(f"[red]GUI error: {e}[/red]")
            console.print("[yellow]Falling back to CLI...[/yellow]")
            os.system(f'"{sys.executable}" web_scraper.py')
    
    elif choice == "demo":
        console.print("\n[green]🎬 Running demo examples...[/green]")
        os.system(f'"{sys.executable}" examples.py')
    
    elif choice == "help":
        console.print(Panel(
            "[bold]Web Scraper Help[/bold]\n\n"
            "[cyan]Features:[/cyan]\n"
            "• Extract content from any website\n"
            "• AI-powered analysis (OpenAI + Ollama)\n"
            "• Export to Word, CSV, JSON formats\n"
            "• Contact info & pricing extraction\n"
            "• GUI and CLI interfaces\n\n"
            "[cyan]Quick Start:[/cyan]\n"
            "1. Enter any website URL\n"
            "2. Ask what info you want\n"
            "3. Get AI-analyzed results\n"
            "4. Export in your preferred format\n\n"
            "[green]AI Status:[/green] Ollama (FREE) is active!",
            title="Help",
            border_style="green"
        ))
        input("\nPress Enter to return to menu...")
        main()

if __name__ == "__main__":
    main()
