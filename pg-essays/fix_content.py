"""
Fix article content - remove duplicates and improve paragraph structure.
"""

import os
import re
from tqdm import tqdm
from config import ARTICLES_DIR


def fix_article_content(filepath):
    """Fix article content - remove duplicates and format paragraphs."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split frontmatter and body
    parts = content.split('---', 2)
    if len(parts) < 3:
        return False

    frontmatter = parts[1].strip()
    body = parts[2].strip()

    # Check for duplicate content (same content repeated)
    # Use a sample from middle of content to detect duplicates
    if len(body) > 2000:
        # Skip initial date/title, take sample from chars 100-600
        sample_start = min(100, len(body) // 10)
        sample_end = min(600, len(body) // 5)
        sample = body[sample_start:sample_end]

        # Look for this sample appearing again later in the text
        second_occurrence = body.find(sample, sample_end + 500)
        if second_occurrence > 0:
            # Content is duplicated, estimate where the duplicate starts
            # and take only the first half
            duplicate_start = second_occurrence - sample_start
            body = body[:duplicate_start].strip()

    # Convert single newlines within text to proper paragraph breaks
    # The original HTML uses single \n for line wraps and blank lines for paragraph breaks
    lines = body.split('\n')

    # Find the title line and date line
    processed_lines = []
    in_content = False
    current_paragraph = []

    for line in lines:
        stripped = line.strip()

        # Skip empty lines but mark paragraph boundaries
        if not stripped:
            if current_paragraph:
                processed_lines.append(' '.join(current_paragraph))
                processed_lines.append('')  # Add blank line for paragraph break
                current_paragraph = []
            continue

        # Check if this line starts with a date (like "July 2023") - keep as separate line
        if re.match(r'^(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}$', stripped):
            if current_paragraph:
                processed_lines.append(' '.join(current_paragraph))
                processed_lines.append('')
                current_paragraph = []
            processed_lines.append(stripped)
            processed_lines.append('')
            continue

        # Check if line is a section marker or note reference
        if stripped.startswith('#') or stripped.startswith('[') and stripped.endswith(']'):
            if current_paragraph:
                processed_lines.append(' '.join(current_paragraph))
                processed_lines.append('')
                current_paragraph = []
            processed_lines.append(stripped)
            continue

        # Check if this line ends a sentence (ends with . ! ?) and next line likely starts new paragraph
        current_paragraph.append(stripped)

        # If line ends with sentence-ending punctuation and is reasonably long,
        # consider it might be end of paragraph
        if len(current_paragraph) >= 3 and stripped[-1] in '.!?':
            # Join and check if we have a complete thought
            para_text = ' '.join(current_paragraph)
            if len(para_text) > 200:  # Reasonable paragraph size
                processed_lines.append(para_text)
                processed_lines.append('')
                current_paragraph = []

    # Don't forget the last paragraph
    if current_paragraph:
        processed_lines.append(' '.join(current_paragraph))

    # Reconstruct body - join lines and clean up extra blank lines
    new_body = '\n'.join(processed_lines)
    new_body = re.sub(r'\n{3,}', '\n\n', new_body)  # Max 2 newlines
    new_body = new_body.strip()

    # Reconstruct content
    new_content = f"---\n{frontmatter}\n---\n\n{new_body}\n"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)

    return True


def fix_all_articles():
    """Fix all article files."""
    if not os.path.exists(ARTICLES_DIR):
        print("Articles directory not found.")
        return

    files = sorted([f for f in os.listdir(ARTICLES_DIR) if f.endswith('.md')])
    print(f"Fixing content for {len(files)} articles...")

    fixed = 0
    for filename in tqdm(files, desc="Fixing articles"):
        filepath = os.path.join(ARTICLES_DIR, filename)
        if fix_article_content(filepath):
            fixed += 1

    print(f"Done! Fixed {fixed} articles.")


if __name__ == "__main__":
    fix_all_articles()
