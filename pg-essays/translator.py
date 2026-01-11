"""
Paul Graham Essays Scraper - Translation Module (with concurrent processing)
"""

import os
import re
import json
import time
import requests
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed
from config import (
    API_URL, API_KEY, MODEL,
    ARTICLES_DIR, TRANSLATED_DIR, PROGRESS_FILE,
    TRANSLATE_DELAY, MAX_RETRIES, TRANSLATE_PROMPT
)

# Simple title translation prompt
TITLE_TRANSLATE_PROMPT = "将以下英文标题翻译成中文，只输出翻译结果：\n{text}"

# Concurrency settings
CONCURRENT_REQUESTS = 10


def load_progress():
    """Load translation progress from file."""
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"scraped": [], "translated": [], "articles": []}


def save_progress(progress):
    """Save translation progress to file."""
    with open(PROGRESS_FILE, 'w', encoding='utf-8') as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)


def call_translation_api(prompt, retries=MAX_RETRIES):
    """Call translation API with given prompt."""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7,
    }

    for attempt in range(retries):
        try:
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=60
            )
            response.raise_for_status()
            result = response.json()
            return result['choices'][0]['message']['content'].strip()

        except requests.RequestException as e:
            if attempt < retries - 1:
                wait_time = (attempt + 1) * 3
                print(f"  Retry {attempt + 1}/{retries} after {wait_time}s: {e}")
                time.sleep(wait_time)
            else:
                print(f"  Translation failed after {retries} attempts: {e}")
                return None
        except (KeyError, IndexError) as e:
            print(f"  Invalid API response: {e}")
            return None

    return None


def extract_step2(text):
    """Extract step2 from YAML-like output."""
    # Try to find step2 value
    match = re.search(r'step2:\s*["\']?(.+?)["\']?\s*$', text, re.MULTILINE)
    if match:
        result = match.group(1).strip()
        # Unescape \\n to actual newlines
        result = result.replace('\\n', '\n')
        return result

    # Fallback: if no step2 found, return the whole response
    return text


def translate_text(text, retries=MAX_RETRIES):
    """Translate paragraph text using Gemini API."""
    prompt = TRANSLATE_PROMPT.format(text=text)
    raw_result = call_translation_api(prompt, retries)
    if raw_result:
        return extract_step2(raw_result)
    return None


def translate_title(title, retries=MAX_RETRIES):
    """Translate article title using simpler prompt."""
    prompt = TITLE_TRANSLATE_PROMPT.format(text=title)
    return call_translation_api(prompt, retries)


def parse_markdown_article(filepath):
    """Parse a Markdown article file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split frontmatter and content
    parts = content.split('---', 2)
    if len(parts) >= 3:
        frontmatter = parts[1].strip()
        body = parts[2].strip()
    else:
        frontmatter = ""
        body = content

    # Parse frontmatter
    meta = {}
    for line in frontmatter.split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            meta[key.strip()] = value.strip().strip('"')

    return meta, body


def split_into_paragraphs(text):
    """Split text into paragraphs for translation."""
    # Remove the title line (starts with #)
    lines = text.split('\n')
    content_lines = []
    skip_title = True

    for line in lines:
        if skip_title and line.startswith('#'):
            continue
        skip_title = False
        content_lines.append(line)

    text = '\n'.join(content_lines)

    # Split by double newlines (paragraphs are separated by blank lines)
    paragraphs = re.split(r'\n\n+', text)

    # Filter out empty paragraphs and very short ones (like dates or note markers)
    result = []
    for p in paragraphs:
        p = p.strip()
        # Skip very short paragraphs (dates, markers, etc.)
        if not p or len(p) < 20:
            continue
        # Skip note reference markers like [1], [2]
        if re.match(r'^\[\d+\]$', p):
            continue
        result.append(p)

    return result


def translate_paragraph_with_index(args):
    """Translate a single paragraph with its index (for concurrent processing)."""
    index, para = args
    translated = translate_text(para)
    if translated:
        return index, {'en': para, 'zh': translated}
    else:
        return index, {'en': para, 'zh': f"[翻译失败] {para}"}


def translate_article(filepath):
    """Translate a single article using concurrent requests."""
    meta, body = parse_markdown_article(filepath)
    paragraphs = split_into_paragraphs(body)

    if not paragraphs:
        print(f"  No content to translate in {filepath}")
        return None

    title = meta.get('title', '')

    # Translate title first (using simpler prompt)
    title_zh = None
    if title:
        print(f"  Translating title: {title[:50]}...")
        title_zh = translate_title(title)

    # Prepare indexed paragraphs for concurrent translation
    indexed_paragraphs = list(enumerate(paragraphs))
    results = [None] * len(paragraphs)

    # Translate paragraphs concurrently
    print(f"  Translating {len(paragraphs)} paragraphs ({CONCURRENT_REQUESTS} concurrent)...")
    with ThreadPoolExecutor(max_workers=CONCURRENT_REQUESTS) as executor:
        futures = {executor.submit(translate_paragraph_with_index, item): item[0]
                   for item in indexed_paragraphs}

        with tqdm(total=len(paragraphs), desc="  Paragraphs", leave=False) as pbar:
            for future in as_completed(futures):
                try:
                    idx, result = future.result()
                    results[idx] = result
                except Exception as e:
                    idx = futures[future]
                    results[idx] = {'en': paragraphs[idx], 'zh': f"[翻译失败] {paragraphs[idx]}"}
                    print(f"  Error translating paragraph {idx}: {e}")
                pbar.update(1)

    return {
        'meta': meta,
        'title_zh': title_zh or title,
        'paragraphs': results
    }


def save_bilingual_markdown(translated_article, output_dir):
    """Save translated article as bilingual Markdown."""
    meta = translated_article['meta']
    slug = meta.get('slug', 'unknown')
    index = meta.get('index', '000')

    filename = f"{index:0>3}_{slug}_bilingual.md"
    filepath = os.path.join(output_dir, filename)

    # Clean up title_zh (remove any markdown formatting from translation)
    title_zh = translated_article["title_zh"]
    title_zh = title_zh.lstrip('#').strip()  # Remove leading # if any

    # Build content
    lines = [
        "---",
        f'title: "{meta.get("title", "")}"',
        f'title_zh: "{title_zh}"',
        f'slug: {slug}',
        f'date: "{meta.get("date", "")}"',
        f'url: {meta.get("url", "")}',
        "---",
        "",
        f"# {meta.get('title', '')}",
        f"## {title_zh}",
        "",
    ]

    for pair in translated_article['paragraphs']:
        # English paragraph (original format)
        lines.append(pair['en'])
        lines.append("")
        # Chinese translation
        lines.append(pair['zh'])
        lines.append("")
        # Separator between paragraph pairs
        lines.append("---")
        lines.append("")

    content = '\n'.join(lines)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

    return filepath


def translate_all_articles(resume=True):
    """Translate all scraped articles."""
    # Ensure directories exist
    os.makedirs(TRANSLATED_DIR, exist_ok=True)

    # Load progress
    progress = load_progress()
    translated_slugs = set(progress.get('translated', []))

    # Get list of articles to translate
    if not os.path.exists(ARTICLES_DIR):
        print(f"Articles directory not found: {ARTICLES_DIR}")
        print("Please run scraper.py first.")
        return

    article_files = sorted([
        f for f in os.listdir(ARTICLES_DIR)
        if f.endswith('.md')
    ])

    if not article_files:
        print("No articles found to translate.")
        return

    # Filter already translated
    if resume:
        pending_files = []
        for f in article_files:
            # Extract slug from filename (e.g., "001_greatwork.md" -> "greatwork")
            slug = f.rsplit('.', 1)[0].split('_', 1)[-1] if '_' in f else f.rsplit('.', 1)[0]
            if slug not in translated_slugs:
                pending_files.append(f)
    else:
        pending_files = article_files

    if not pending_files:
        print("All articles already translated!")
        return

    print(f"Translating {len(pending_files)} articles (skipping {len(translated_slugs)} already done)...")

    for filename in tqdm(pending_files, desc="Translating"):
        filepath = os.path.join(ARTICLES_DIR, filename)
        print(f"\nProcessing: {filename}")

        # Translate
        result = translate_article(filepath)

        if result:
            # Save bilingual version
            output_path = save_bilingual_markdown(result, TRANSLATED_DIR)
            print(f"  Saved: {output_path}")

            # Update progress
            slug = result['meta'].get('slug', filename)
            if 'translated' not in progress:
                progress['translated'] = []
            progress['translated'].append(slug)
            save_progress(progress)

    print(f"\nTranslation complete! Files saved to {TRANSLATED_DIR}/")


if __name__ == "__main__":
    translate_all_articles()
