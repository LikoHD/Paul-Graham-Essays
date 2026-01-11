import requests
import json

# First API call with reasoning
response = requests.post(
  url="https://openrouter.ai/api/v1/chat/completions",
  headers={
    "Authorization": "Bearer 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",
    "Content-Type": "application/json",
  },
  data=json.dumps({
    "model": "google/gemini-3-flash-preview",
    "messages": [
        {
          "role": "user",
          "content": "How many r's are in the word 'strawberry'?"
        }
      ],
    "reasoning": {"enabled": True}
  })
)

# Extract the assistant message with reasoning_details
response = response.json()
response = response['choices'][0]['message']

# Preserve the assistant message with reasoning_details
messages = [
  {"role": "user", "content": "How many r's are in the word 'strawberry'?"},
  {
    "role": "assistant",
    "content": response.get('content'),
    "reasoning_details": response.get('reasoning_details')  # Pass back unmodified
  },
  {"role": "user", "content": "Are you sure? Think carefully."}
]

# Second API call - model continues reasoning from where it left off
response2 = requests.post(
  url="https://openrouter.ai/api/v1/chat/completions",
  data=json.dumps({
    "model": "google/gemini-3-flash-preview",
    "messages": messages,  # Includes preserved reasoning_details
    "reasoning": {"enabled": True}
  })
)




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