# အခန်း ၆: Tools နှင့် Integration

Agent တွေက tools တွေကြောင့် ပိုအစွမ်းထက်လာပါတယ်။

## Tool Types

### Web Search

```python
import requests

def web_search(query: str) -> str:
    """ဝဘ်မှာ ရှာဖွေပါ"""
    # SerpAPI or Tavily API သုံးပါ
    api_key = "your-api-key"
    url = "https://api.tavily.com/search"
    response = requests.post(url, json={
        "api_key": api_key,
        "query": query,
        "max_results": 3
    })
    results = response.json()["results"]
    return "\n".join(r["content"] for r in results)
```

### Code Execution

```python
import subprocess

def execute_code(code: str) -> str:
    """Python code ကို run ပေးပါ"""
    try:
        result = subprocess.run(
            ["python3", "-c", code],
            capture_output=True, text=True, timeout=10
        )
        return result.stdout or result.stderr
    except subprocess.TimeoutExpired:
        return "Timeout: code က အရမ်းကြာနေတယ်"
```

### File Operations

```python
def read_file(path: str) -> str:
    """ဖိုင်ဖတ်ပါ"""
    with open(path, "r") as f:
        return f.read()

def write_file(path: str, content: str) -> str:
    """ဖိုင်ရေးပါ"""
    with open(path, "w") as f:
        f.write(content)
    return f"ဖိုင်ရေးပြီးပါပြီ: {path}"
```

### Database Access

```python
import sqlite3

def query_database(sql: str) -> str:
    """Database query run ပေးပါ"""
    conn = sqlite3.connect("data.db")
    cursor = conn.execute(sql)
    results = cursor.fetchall()
    conn.close()
    return str(results)
```

### API Calls

```python
import requests

def call_api(url: str, method: str = "GET", data: dict = None) -> str:
    """API call လုပ်ပါ"""
    if method == "GET":
        response = requests.get(url)
    elif method == "POST":
        response = requests.post(url, json=data)
    return response.text
```

### Browser Automation

```python
# Playwright သုံးခြင်း
from playwright.sync_api import sync_playwright

def browse_website(url: str) -> str:
    """Website ကို browse လုပ်ပြီး content ယူပါ"""
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        content = page.content()
        browser.close()
        return content[:2000]  # ပထမ 2000 chars
```

## MCP (Model Context Protocol)

Anthropic ရဲ့ standard protocol ပါ - Agent တွေကို tools တွေနှင့် ချိတ်ဆက်ပေးပါတယ်။

```json
// MCP server config
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path"]
    },
    "database": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-sqlite", "db.sqlite"]
    }
  }
}
```

## Custom Tool ရေးခြင်း

```python
from dataclasses import dataclass
from typing import Callable

@dataclass
class Tool:
    name: str
    description: str
    function: Callable[[str], str]

# Tool registry
class ToolRegistry:
    def __init__(self):
        self.tools: dict[str, Tool] = {}

    def register(self, tool: Tool):
        self.tools[tool.name] = tool

    def execute(self, name: str, args: str) -> str:
        if name in self.tools:
            return self.tools[name].function(args)
        return f"Tool ရှာမတွေ့ပါ: {name}"

    def get_descriptions(self) -> str:
        return "\n".join(
            f"- {t.name}: {t.description}"
            for t in self.tools.values()
        )

# သုံးခြင်း
registry = ToolRegistry()
registry.register(Tool("search", "ဝဘ်မှာ ရှာပါ", web_search))
registry.register(Tool("code", "Code run ပေးပါ", execute_code))
```

## လေ့ကျင့်ခန်း

1. ToolRegistry မှာ weather tool ထည့်ပါ
2. MCP filesystem server ကို test လုပ်ကြည့်ပါ
3. Agent တစ်ခုရေးပြီး tools ၃ ခု ချိတ်ဆက်ပါ
