# Tool Use Pattern
# Agent မှာ tools ဘယ်လို ချိတ်ဆက်ရလဲ

import os
import json
from dataclasses import dataclass
from typing import Callable, Any
from openai import OpenAI

client = OpenAI()

# ===== Tool System =====

@dataclass
class Tool:
    """Tool definition"""
    name: str
    description: str
    parameters: dict
    function: Callable[[dict], str]

class ToolRegistry:
    """Tool များ စီမံခန့်ခွဲခြင်း"""

    def __init__(self):
        self.tools: dict[str, Tool] = {}

    def register(self, tool: Tool):
        """Tool ထည့်ခြင်း"""
        self.tools[tool.name] = tool
        print(f"✅ Tool registered: {tool.name}")

    def get_openai_tools(self) -> list:
        """OpenAI format ဖြင့် tools ရယူခြင်း"""
        return [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.parameters,
                }
            }
            for tool in self.tools.values()
        ]

    def execute(self, name: str, args: dict) -> str:
        """Tool execute လုပ်ခြင်း"""
        if name not in self.tools:
            return json.dumps({"error": f"Unknown tool: {name}"})
        return self.tools[name].function(args)

# ===== Tool Implementations =====

def search_knowledge(args: dict) -> str:
    """ဗဟုသုတ ရှာဖွေခြင်း"""
    query = args["query"]
    # Demo: real implementation မှာ database/vector DB သုံးပါ
    knowledge = {
        "rust": "Rust က Mozilla က ဖန်တီးတဲ့ system programming language ပါ။ Memory safe ဖြစ်ပါတယ်။",
        "python": "Python က Guido van Rossum က ဖန်တီးတဲ့ high-level language ပါ။",
        "myanmar": "မြန်မာနိုင်ငံက အရှေ့တောင်အာရှမှာ ရှိပါတယ်။",
    }
    for key, value in knowledge.items():
        if key in query.lower():
            return value
    return f"'{query}' အကြောင်း မသိပါ"

def format_text(args: dict) -> str:
    """စာသား format လုပ်ခြင်း"""
    text = args["text"]
    style = args.get("style", "normal")

    if style == "uppercase":
        return text.upper()
    elif style == "lowercase":
        return text.lower()
    elif style == "title":
        return text.title()
    return text

def count_words(args: dict) -> str:
    """စာလုံးရေ ရေတွက်ခြင်း"""
    text = args["text"]
    words = len(text.split())
    chars = len(text)
    return json.dumps({"words": words, "characters": chars})

# ===== Setup Registry =====

registry = ToolRegistry()

registry.register(Tool(
    name="search_knowledge",
    description="ဗဟုသုတ အချက်အလက် ရှာဖွေပါ",
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "ရှာဖွေမည့် စာသား"}
        },
        "required": ["query"]
    },
    function=search_knowledge
))

registry.register(Tool(
    name="format_text",
    description="စာသားကို style အမျိုးမျိုးဖြင့် format လုပ်ပါ",
    parameters={
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "format လုပ်မည့် စာသား"},
            "style": {"type": "string", "enum": ["uppercase", "lowercase", "title"], "description": "style"}
        },
        "required": ["text"]
    },
    function=format_text
))

registry.register(Tool(
    name="count_words",
    description="စာသားထဲမှာ စာလုံးရေ ရေတွက်ပါ",
    parameters={
        "type": "object",
        "properties": {
            "text": {"type": "string", "description": "ရေတွက်မည့် စာသား"}
        },
        "required": ["text"]
    },
    function=count_words
))

# ===== Agent =====

def agent(message: str) -> str:
    """Tool သုံးတဲ့ agent"""

    messages = [
        {"role": "system", "content": "သင်က tool တွေသုံးပြီး ကူညီပေးတဲ့ agent ဖြစ်ပါတယ်။"},
        {"role": "user", "content": message}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=registry.get_openai_tools(),
        tool_choice="auto"
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        messages.append(msg)
        for tc in msg.tool_calls:
            args = json.loads(tc.function.arguments)
            result = registry.execute(tc.function.name, args)
            print(f"  🔧 {tc.function.name}({args}) → {result}")
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})

        final = client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        return final.choices[0].message.content

    return msg.content

# ===== Main =====

if __name__ == "__main__":
    print("🔧 Tool Use Agent\n")

    tests = [
        "Rust ဆိုတာ ဘာလဲ ရှာပေးပါ",
        "'hello world' ကို uppercase လုပ်ပေးပါ",
        "'AI Agent သင်ယူလမ်းညွှန်' မှာ စာလုံးရေ ဘယ်လောက်လဲ",
    ]

    for t in tests:
        print(f"👤 {t}")
        print(f"🤖 {agent(t)}\n")
