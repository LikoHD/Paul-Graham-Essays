"""
Paul Graham Essays Scraper - Article Scraping Module
"""

import os
import re
import json
import time
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
from config import (
    BASE_URL, ARTICLES_URL, ARTICLES_DIR,
    PROGRESS_FILE, REQUEST_DELAY, MAX_RETRIES
)


def load_progress():
    """Load scraping progress from file."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"scraped": [], "articles": []}


def save_progress(progress):
    """Save scraping progress to file."""
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)


def get_article_list():
    """Fetch and parse the article list from Paul Graham's website."""
    print("Fetching article list...")
    response = requests.get(ARTICLES_URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')
    articles = []

    # Find all links in the page
    for link in soup.find_all('a', href=True):
        href = link.get('href', '')
        title = link.get_text(strip=True)

        # Filter: only .html files, not external links, not empty titles
        if (href.endswith('.html') and
            not href.startswith('http') and
            href != 'index.html' and
            href != 'rss.html' and
            title and
            len(title) > 1):

            # Skip duplicates
            slug = href.replace('.html', '')
            if not any(a['slug'] == slug for a in articles):
                articles.append({
                    'slug': slug,
                    'title': title,
                    'url': f"{BASE_URL}/{href}"
                })

    print(f"Found {len(articles)} articles")
    return articles


def extract_article_content(html, url):
    """Extract article content from HTML."""
    soup = BeautifulSoup(html, 'html.parser')

    # Try to find the title from the image alt text or first heading
    title = ""
    title_img = soup.find('img')
    if title_img and title_img.get('alt'):
        title = title_img.get('alt')

    # Extract text content
    # Paul Graham's site uses tables for layout
    # The main content is usually in the second or third table
    tables = soup.find_all('table')

    content_parts = []
    date = ""

    for table in tables:
        # Get all text from the table
        text = table.get_text(separator='\n', strip=True)

        # Skip very short content (navigation, etc.)
        if len(text) < 100:
            continue

        # Try to extract date (usually in format "Month Year")
        date_match = re.search(r'^([A-Z][a-z]+ \d{4})', text)
        if date_match and not date:
            date = date_match.group(1)

        content_parts.append(text)

    # Join all content parts
    full_content = '\n\n'.join(content_parts)

    # Clean up the content
    full_content = clean_content(full_content)

    return {
        'title': title,
        'date': date,
        'content': full_content,
        'url': url
    }


def clean_content(text):
    """Clean up extracted text content."""
    # Remove excessive whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Remove leading/trailing whitespace from each line
    lines = [line.strip() for line in text.split('\n')]
    text = '\n'.join(lines)

    # Remove any remaining excessive blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    return text.strip()


def scrape_article(url, retries=MAX_RETRIES):
    """Scrape a single article with retry logic."""
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            return extract_article_content(response.text, url)
        except requests.RequestException as e:
            if attempt < retries - 1:
                wait_time = (attempt + 1) * 2
                print(f"  Retry {attempt + 1}/{retries} after {wait_time}s: {e}")
                time.sleep(wait_time)
            else:
                print(f"  Failed after {retries} attempts: {e}")
                return None
    return None


def save_article_markdown(article, index, articles_dir):
    """Save article as Markdown file."""
    filename = f"{index:03d}_{article['slug']}.md"
    filepath = os.path.join(articles_dir, filename)

    # Create YAML frontmatter
    content = f"""---
title: "{article.get('title', article['slug'])}"
slug: {article['slug']}
date: "{article.get('date', '')}"
url: {article['url']}
index: {index}
---

# {article.get('title', article['slug'])}

{article.get('content', '')}
"""

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath


def scrape_all_articles(resume=True):
    """Scrape all articles with progress tracking."""
    # Ensure articles directory exists
    os.makedirs(ARTICLES_DIR, exist_ok=True)

    # Load progress
    progress = load_progress() if resume else {"scraped": [], "articles": []}

    # Get article list (or use cached)
    if not progress.get('articles'):
        articles = get_article_list()
        progress['articles'] = articles
        save_progress(progress)
    else:
        articles = progress['articles']
        print(f"Using cached article list ({len(articles)} articles)")

    # Scrape each article
    scraped_slugs = set(progress.get('scraped', []))
    pending = [(i, a) for i, a in enumerate(articles, 1) if a['slug'] not in scraped_slugs]

    if not pending:
        print("All articles already scraped!")
        return articles

    print(f"Scraping {len(pending)} pending articles (skipping {len(scraped_slugs)} already done)...")

    for index, article in tqdm(pending, desc="Scraping"):
        # Scrape article
        result = scrape_article(article['url'])

        if result:
            # Merge result with article info
            article.update(result)

            # Save as Markdown
            save_article_markdown(article, index, ARTICLES_DIR)

            # Update progress
            progress['scraped'].append(article['slug'])
            save_progress(progress)

        # Rate limiting
        time.sleep(REQUEST_DELAY)

    print(f"Scraping complete! {len(progress['scraped'])} articles saved to {ARTICLES_DIR}/")
    return articles


if __name__ == "__main__":
    scrape_all_articles()
