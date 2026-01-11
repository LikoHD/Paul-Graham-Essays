"""
Paul Graham Essays Scraper - Configuration
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    print("Warning: OPENROUTER_API_KEY not found in environment variables or .env file.")

MODEL = "google/gemini-3-flash-preview"

# Scraper Configuration
BASE_URL = "https://www.paulgraham.com"
ARTICLES_URL = f"{BASE_URL}/articles.html"

# Directories
ARTICLES_DIR = "articles"
TRANSLATED_DIR = "translated"
OUTPUT_DIR = "output"

# Progress tracking
PROGRESS_FILE = "progress.json"

# Rate limiting
REQUEST_DELAY = .5  # seconds between requests
TRANSLATE_DELAY = 0.5  # seconds between translation API calls
MAX_RETRIES = 3

# Translation prompt
TRANSLATE_PROMPT = """你是一位专业的科技文章译者，请基于上下文进行意译并润色，保持信息密度与语气风格。

输入字段包含英文原文：
{text}

请严格执行：
1. 从上述字段抽取原文。
2. 将原文译成中文，放入 step1。
3. 在不改变原意的前提下进行用词表达意译润色 step1，使表达更自然、逻辑更清晰，放入 step2。

- id: 1
  step1: "Initial translation"
  step2: "Refined translation"

要求：
- 像老朋友一般写的传记一样表达自然；专有名词保留英文或首次括注。
- 不添加解释、评注或前后缀。
- step1/step2 必须是单行字符串；如需换行，用 \\n 表示。
"""

# EPUB Configuration
EPUB_TITLE = "Paul Graham 创业与思考"
EPUB_AUTHOR = "Paul Graham"
EPUB_LANGUAGE = "zh"
EPUB_FILENAME = "paul_graham_essays.epub"
