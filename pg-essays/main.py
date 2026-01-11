"""
Paul Graham Essays Scraper - Main Entry Point

Usage:
    python main.py              # Run all steps
    python main.py scrape       # Only scrape articles
    python main.py translate    # Only translate articles
    python main.py build        # Only build EPUB
    python main.py --fresh      # Start from scratch (ignore progress)
"""

import sys
import os

# Change to script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from scraper import scrape_all_articles
from translator import translate_all_articles
from epub_builder import build_epub


def print_usage():
    print(__doc__)


def main():
    args = sys.argv[1:]

    # Check for --fresh flag
    resume = '--fresh' not in args
    args = [a for a in args if a != '--fresh']

    if not args:
        # Run all steps
        print("=" * 60)
        print("Step 1: Scraping articles")
        print("=" * 60)
        scrape_all_articles(resume=resume)

        print("\n" + "=" * 60)
        print("Step 2: Translating articles")
        print("=" * 60)
        translate_all_articles(resume=resume)

        print("\n" + "=" * 60)
        print("Step 3: Building EPUB")
        print("=" * 60)
        build_epub()

        print("\n" + "=" * 60)
        print("All done!")
        print("=" * 60)

    elif args[0] == 'scrape':
        scrape_all_articles(resume=resume)

    elif args[0] == 'translate':
        translate_all_articles(resume=resume)

    elif args[0] == 'build':
        build_epub()

    elif args[0] in ['-h', '--help', 'help']:
        print_usage()

    else:
        print(f"Unknown command: {args[0]}")
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
