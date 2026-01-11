"""
Paul Graham Essays Scraper - EPUB Builder Module
"""

import os
import re
import io
from ebooklib import epub
from PIL import Image, ImageDraw, ImageFont
from config import (
    TRANSLATED_DIR, OUTPUT_DIR,
    EPUB_TITLE, EPUB_AUTHOR, EPUB_LANGUAGE, EPUB_FILENAME
)


# CSS styles for the EPUB
EPUB_CSS = """
body {
    font-family: Georgia, serif;
    line-height: 1.8;
    margin: 1em;
}

h1 {
    font-size: 1.5em;
    margin-bottom: 0.5em;
    color: #333;
}

h1.title-zh {
    font-size: 1.3em;
    color: #666;
    margin-top: 0;
    margin-bottom: 1.5em;
}

.paragraph {
    margin-bottom: 1.5em;
}

.en {
    color: #333;
    font-size: 1em;
    margin-bottom: 0.8em;
}

.zh {
    color: #333;
    font-size: 1em;
}

hr {
    border: none;
    border-top: 1px solid #eee;
    margin: 1.5em 0;
}

.meta {
    color: #999;
    font-size: 0.85em;
    margin-bottom: 2em;
}
"""


def parse_bilingual_markdown(filepath):
    """Parse a bilingual Markdown file."""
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

    # Parse paragraphs - actual format is:
    # English paragraph
    #
    # Chinese paragraph
    #
    # ---
    paragraphs = []

    # Split by --- separators
    sections = re.split(r'\n---\n', body)

    for section in sections:
        section = section.strip()
        if not section:
            continue

        # Skip title lines (# or ##)
        if section.startswith('#'):
            continue

        # Split by double newline to get English and Chinese parts
        parts = re.split(r'\n\n+', section, 1)

        if len(parts) == 2:
            en_text = parts[0].strip()
            zh_text = parts[1].strip()

            # Skip if either part is empty or looks like a title
            if en_text and zh_text and not en_text.startswith('#'):
                paragraphs.append({
                    'en': en_text,
                    'zh': zh_text
                })

    return meta, paragraphs


def create_chapter_html(meta, paragraphs):
    """Create HTML content for a chapter."""
    title = meta.get('title', 'Untitled')
    title_zh = meta.get('title_zh', title)
    date = meta.get('date', '')
    url = meta.get('url', '')

    html_parts = [
        '<html xmlns="http://www.w3.org/1999/xhtml">',
        '<head>',
        f'<title>{escape_html(title)}</title>',
        '<link rel="stylesheet" type="text/css" href="style.css"/>',
        '</head>',
        '<body>',
        f'<h1>{escape_html(title)}</h1>',
        f'<h1 class="title-zh">{escape_html(title_zh)}</h1>',
    ]

    if date or url:
        meta_parts = []
        if date:
            meta_parts.append(date)
        if url:
            meta_parts.append(f'<a href="{url}">Original</a>')
        html_parts.append(f'<p class="meta">{" | ".join(meta_parts)}</p>')

    for para in paragraphs:
        html_parts.extend([
            '<div class="paragraph">',
            f'<p class="en">{escape_html(para["en"])}</p>',
            f'<p class="zh">{escape_html(para["zh"])}</p>',
            '</div>',
        ])

    html_parts.extend([
        '</body>',
        '</html>'
    ])

    return '\n'.join(html_parts)


def escape_html(text):
    """Escape HTML special characters."""
    return (text
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
            .replace('"', '&quot;'))


def create_about_author_page():
    """Create the About Author page."""
    return '''<html xmlns="http://www.w3.org/1999/xhtml">
<head>
<title>About the Author</title>
<link rel="stylesheet" type="text/css" href="style.css"/>
</head>
<body>
<h1>About the Author</h1>
<h1 class="title-zh">关于作者</h1>

<div class="paragraph">
<p class="en">Paul Graham is a programmer, writer, and investor. In 1995, he and Robert Morris started Viaweb, the first software as a service company. Viaweb was acquired by Yahoo in 1998, where it became Yahoo Store. In 2001 he started publishing essays on paulgraham.com, which now gets around 25 million page views per year. In 2005 he and Jessica Livingston, Robert Morris, and Trevor Blackwell started Y Combinator, the first of a new type of startup incubator. Since 2005 Y Combinator has funded over 3000 startups, including Airbnb, Dropbox, Stripe, and Reddit. In 2019 he published a new Lisp dialect written in itself called Bel.</p>
<p class="zh">保罗·格雷厄姆（Paul Graham）集程序员、作家和投资人身份于一身。1995 年，他与罗伯特·莫里斯共同创办了全球首家 SaaS（软件即服务）公司 Viaweb。1998 年 Viaweb 被雅虎收购，更名为雅虎商店（Yahoo Store）。2001 年，他开始在个人网站 paulgraham.com 上发表随笔，目前该网站的年访问量已达 2500 万次左右。2005 年，他联合杰西卡·利文斯顿、罗伯特·莫里斯及特雷弗·布莱克威尔创立了 Y Combinator，开创了新型创业孵化器的先河。自 2005 年至今，Y Combinator 已资助了包括 Airbnb、Dropbox、Stripe 和 Reddit 在内的 3000 多家初创公司。2019 年，他发布了一种名为 Bel 的新 Lisp 方言，该语言采用自举（用自身编写）方式实现。</p>
</div>

<div class="paragraph">
<p class="en">Paul is the author of On Lisp (Prentice Hall, 1993), ANSI Common Lisp (Prentice Hall, 1995), and Hackers &amp; Painters (O'Reilly, 2004). He has an AB from Cornell and a PhD in Computer Science from Harvard, and studied painting at RISD and the Accademia di Belle Arti in Florence.</p>
<p class="zh">保罗（Paul Graham）著有《On Lisp》（Prentice Hall，1993）、《ANSI Common Lisp》（Prentice Hall，1995）以及《黑客与画家》（O'Reilly，2004）。他本科毕业于康奈尔大学，并获得哈佛大学计算机科学博士学位，此外还曾就读于罗德岛设计学院（RISD）和佛罗伦萨美术学院学习绘画。</p>
</div>

</body>
</html>'''


def create_cover_image():
    """Create a minimalist cover image for the EPUB."""
    # Cover dimensions (standard EPUB ratio)
    width, height = 1600, 2400

    # Colors - light gray theme
    bg_color = (212, 212, 212)  # Light gray background
    text_color = (40, 40, 40)  # Dark gray for main text
    accent_color = (80, 80, 80)  # Medium gray for subtitle

    # Create image
    img = Image.new('RGB', (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    # Try to use system fonts, fallback to default
    try:
        # macOS system fonts - larger sizes
        title_font = ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', 160)
        subtitle_font = ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', 75)
        en_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 100)
    except (OSError, IOError):
        try:
            # Alternative paths
            title_font = ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc', 160)
            subtitle_font = ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc', 75)
            en_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 100)
        except (OSError, IOError):
            # Fallback to default font
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
            en_font = ImageFont.load_default()

    # Load and add author photo
    photo_path = os.path.join(OUTPUT_DIR, 'bio-20.jpg')
    if os.path.exists(photo_path):
        try:
            photo = Image.open(photo_path)
            # Resize photo to fit nicely on cover - larger size
            photo_size = 800
            photo = photo.resize((photo_size, photo_size), Image.Resampling.LANCZOS)

            # Create circular mask
            mask = Image.new('L', (photo_size, photo_size), 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.ellipse((0, 0, photo_size, photo_size), fill=255)

            # Apply circular mask
            photo_circular = Image.new('RGB', (photo_size, photo_size), bg_color)
            photo_circular.paste(photo, (0, 0), mask)

            # Paste photo on cover (centered, in upper area)
            photo_x = (width - photo_size) // 2
            photo_y = 200
            img.paste(photo_circular, (photo_x, photo_y))

            # Draw circle border
            draw.ellipse(
                (photo_x - 3, photo_y - 3, photo_x + photo_size + 3, photo_y + photo_size + 3),
                outline=accent_color, width=4
            )
        except Exception as e:
            print(f"Warning: Could not load author photo: {e}")

    # Draw "Paul Graham" in English (moved down for larger photo)
    en_name = "Paul Graham"
    en_bbox = draw.textbbox((0, 0), en_name, font=en_font)
    en_width = en_bbox[2] - en_bbox[0]
    draw.text(((width - en_width) // 2, 1080), en_name, fill=text_color, font=en_font)

    # Draw Chinese title - larger
    zh_title = "创业与思考"
    zh_bbox = draw.textbbox((0, 0), zh_title, font=title_font)
    zh_width = zh_bbox[2] - zh_bbox[0]
    draw.text(((width - zh_width) // 2, 1260), zh_title, fill=text_color, font=title_font)

    # Draw subtitle - larger
    subtitle = "Startups, Technology, and Life"
    sub_bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    sub_width = sub_bbox[2] - sub_bbox[0]
    draw.text(((width - sub_width) // 2, 1500), subtitle, fill=accent_color, font=subtitle_font)

    # Draw decorative line
    line_y = 1660
    draw.line([(350, line_y), (1250, line_y)], fill=accent_color, width=2)

    # Draw author at bottom
    author_text = "Paul Graham"
    author_bbox = draw.textbbox((0, 0), author_text, font=subtitle_font)
    author_width = author_bbox[2] - author_bbox[0]
    draw.text(((width - author_width) // 2, 2080), author_text, fill=accent_color, font=subtitle_font)

    # Convert to bytes
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='JPEG', quality=90)
    img_bytes.seek(0)

    return img_bytes.getvalue()


def build_epub():
    """Build EPUB from translated articles."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Get all translated files
    if not os.path.exists(TRANSLATED_DIR):
        print(f"Translated directory not found: {TRANSLATED_DIR}")
        print("Please run translator.py first.")
        return

    files = sorted([
        f for f in os.listdir(TRANSLATED_DIR)
        if f.endswith('.md')
    ])

    if not files:
        print("No translated articles found.")
        return

    print(f"Building EPUB from {len(files)} articles...")

    # Create EPUB book
    book = epub.EpubBook()

    # Set metadata
    book.set_identifier('Paul Graham 创业与思考')
    book.set_title(EPUB_TITLE)
    book.set_language(EPUB_LANGUAGE)
    book.add_author(EPUB_AUTHOR)

    # Add CSS
    css = epub.EpubItem(
        uid="style",
        file_name="style.css",
        media_type="text/css",
        content=EPUB_CSS
    )
    book.add_item(css)

    # Create and add cover image
    print("Generating cover image...")
    cover_data = create_cover_image()
    book.set_cover("cover.jpg", cover_data)

    chapters = []
    toc = []

    # Add About Author page
    about_chapter = epub.EpubHtml(
        title="About the Author / 关于作者",
        file_name="about.xhtml",
        lang='zh'
    )
    about_chapter.content = create_about_author_page()
    about_chapter.add_item(css)
    book.add_item(about_chapter)
    chapters.append(about_chapter)
    toc.append(epub.Link('about.xhtml', 'About the Author / 关于作者', 'about'))

    # Process each file
    used_slugs = set()
    for i, filename in enumerate(files, 1):
        filepath = os.path.join(TRANSLATED_DIR, filename)
        print(f"  Processing: {filename}")

        meta, paragraphs = parse_bilingual_markdown(filepath)

        if not paragraphs:
            print(f"    Skipping (no content): {filename}")
            continue

        # Create chapter with unique slug
        base_slug = meta.get('slug', f'chapter_{i}')
        slug = base_slug
        counter = 1
        while slug in used_slugs:
            slug = f"{base_slug}_{counter}"
            counter += 1
        used_slugs.add(slug)

        title = meta.get('title', f'Chapter {i}')
        title_zh = meta.get('title_zh', title)

        chapter = epub.EpubHtml(
            title=f"{title} / {title_zh}",
            file_name=f'{slug}.xhtml',
            lang='zh'
        )
        chapter.content = create_chapter_html(meta, paragraphs)
        chapter.add_item(css)

        book.add_item(chapter)
        chapters.append(chapter)
        toc.append(epub.Link(f'{slug}.xhtml', f"{title} / {title_zh}", slug))

    # Add navigation
    book.toc = toc
    book.add_item(epub.EpubNcx())

    # Create nav page manually to avoid empty document issue
    nav = epub.EpubNav()
    nav.content = '''<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">
<head>
<title>目录</title>
</head>
<body>
<nav epub:type="toc">
<h1>目录</h1>
<ol>
''' + '\n'.join([f'<li><a href="{t.href}">{escape_html(t.title)}</a></li>' for t in toc]) + '''
</ol>
</nav>
</body>
</html>'''
    book.add_item(nav)

    # Set spine
    book.spine = ['nav'] + chapters

    # Write EPUB file
    output_path = os.path.join(OUTPUT_DIR, EPUB_FILENAME)
    epub.write_epub(output_path, book)

    print(f"\nEPUB created: {output_path}")
    print(f"Total chapters: {len(chapters)}")

    return output_path


if __name__ == "__main__":
    build_epub()
