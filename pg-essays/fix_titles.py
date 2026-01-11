"""
Fix article titles by re-extracting from the original HTML pages.
"""

import os
import re
import json
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
from config import BASE_URL, ARTICLES_DIR, PROGRESS_FILE


def get_correct_title(url):
    """Extract the correct title from an article page."""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')

        # Try to get title from img alt attribute
        img = soup.find('img')
        if img and img.get('alt'):
            return img.get('alt')

        # Try to get from page title
        if soup.title:
            title = soup.title.get_text(strip=True)
            if title:
                return title

        return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def fix_all_titles():
    """Fix titles in all markdown files."""
    if not os.path.exists(ARTICLES_DIR):
        print("Articles directory not found.")
        return

    files = sorted([f for f in os.listdir(ARTICLES_DIR) if f.endswith('.md')])

    print(f"Fixing titles for {len(files)} articles...")

    for filename in tqdm(files, desc="Fixing titles"):
        filepath = os.path.join(ARTICLES_DIR, filename)

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Extract URL from frontmatter
        url_match = re.search(r'^url:\s*(.+)$', content, re.MULTILINE)
        if not url_match:
            continue

        url = url_match.group(1).strip()

        # Get correct title
        title = get_correct_title(url)
        if not title:
            # Use slug as fallback
            slug_match = re.search(r'^slug:\s*(.+)$', content, re.MULTILINE)
            if slug_match:
                title = slug_match.group(1).strip().replace('-', ' ').title()

        if title:
            # Update title in frontmatter
            content = re.sub(
                r'^title:\s*".*"$',
                f'title: "{title}"',
                content,
                count=1,
                flags=re.MULTILINE
            )

            # Update heading
            content = re.sub(
                r'^# .+$',
                f'# {title}',
                content,
                count=1,
                flags=re.MULTILINE
            )

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

    print("Done fixing titles!")


if __name__ == "__main__":
    fix_all_titles()
