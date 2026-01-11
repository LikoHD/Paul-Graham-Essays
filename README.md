# Paul Graham Essays Scraper & Translator

这是一个用于抓取 Paul Graham 博客文章，利用 LLM (Gemini) 进行中英对照翻译，并生成 EPUB 电子书的工具。
<img width="386" height="540" alt="image" src="https://github.com/user-attachments/assets/52401f62-efe6-4b0c-9bd0-d21c720f4b86" />

<img width="2048" height="1536" alt="image" src="https://github.com/user-attachments/assets/e2290bab-1abc-47ee-b169-f89a36ec13ff" />


## 功能特点

- **自动抓取**: 从 Paul Graham 官网抓取所有文章。
- **智能翻译**: 使用 Gemini API (通过 OpenRouter) 进行高质量的中英对照翻译。
- **双语对照**: 生成的 Markdown 文件保留英文原文和中文译文。
- **EPUB 生成**: 将所有翻译好的文章打包成精美的 EPUB 电子书。
- **断点续传**: 支持抓取和翻译过程的进度保存与恢复。

## 目录结构

```
pg-essays/
├── articles/       # 抓取的原文 Markdown 文件
├── translated/     # 翻译后的双语 Markdown 文件
├── output/         # 生成的 EPUB 电子书
├── config.py       # 配置文件 (API Key 等)
├── main.py         # 主程序入口
├── scraper.py      # 爬虫模块
├── translator.py   # 翻译模块
├── epub_builder.py # EPUB 生成模块
└── requirements.txt # 依赖列表
```

## 快速开始

### 1. 安装依赖

确保已安装 Python 3.8+，然后在项目根目录下运行：

```bash
pip install -r pg-essays/requirements.txt
```

### 2. 配置 API

本需使用 `.env` 文件来管理 API 密钥。

1. 在 `pg-essays` 目录下创建一个 `.env` 文件 (可以使用 `.env.example` 作为模板)。
2. 在 `.env` 文件中设置 `OPENROUTER_API_KEY`。

```bash
# pg-essays/.env
OPENROUTER_API_KEY=your_api_key_here
```

### 3. 运行程序
可以在终端运行以下命令，让翻译在后台运行：

  cd "/Users/bytedance/untitled folder/pg-essays" && nohup /Users/bytedance/.pyenv/versions/3.11.13/bin/python translator.py > translate.log 2>&1 &

  这样翻译会在后台运行，日志输出到 translate.log。你可以用以下命令查看进度：

  # 实时查看进度
  tail -f "/Users/bytedance/untitled folder/pg-essays/translate.log"

  # 查看已翻译的文章数
  ls "/Users/bytedance/untitled folder/pg-essays/translated/" | wc -l

  # 查看最新翻译的文章
  ls -lt "/Users/bytedance/untitled folder/pg-essays/translated/" | head -5

  翻译完成后，继续运行 EPUB 生成：

  cd "/Users/bytedance/untitled folder/pg-essays" && /Users/bytedance/.pyenv/versions/3.11.13/bin/python epub_builder.py



  # 查找翻译进程
  ps aux | grep "translator.py" | grep -v grep

  # 终止进程（替换 PID 为上面查到的进程号）
  kill PID

  # 或者一条命令直接终止
  pkill -f "translator.py"

在项目根目录下运行：

```bash
# 运行完整流程 (抓取 -> 翻译 -> 生成 EPUB)
python pg-essays/main.py

# 仅抓取
python pg-essays/main.py scrape

# 仅翻译 (需要先抓取)
python pg-essays/main.py translate

# 仅生成 EPUB (需要先翻译)
python pg-essays/main.py build
```

## 注意事项

- 翻译过程可能较慢，取决于 API 的速率限制。
- 如果遇到中断，直接重新运行命令即可，程序会自动跳过已完成的部分。
- 使用 `--fresh` 参数可以强制重新开始（**慎用**，会清除所有进度）。

```bash
python pg-essays/main.py --fresh
```

## License

MIT
