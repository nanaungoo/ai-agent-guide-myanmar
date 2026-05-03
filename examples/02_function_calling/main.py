# Function Calling Agent
# Tool သုံးတဲ့ agent - ရာသီဥတု ပြောပြပေးတယ်

import os
import json
from openai import OpenAI

client = OpenAI()

# ===== Tool Definitions =====

# ရာသီဥတ� tool အတွက် function definition
WEATHER_TOOL = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "မြို့တစ်ခုရဲ့ လက်ရှိ ရာသီဥတု ရယူပါ",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "မြို့အမည် (ဥပမာ: ရန်ကုန်, မန္တလေး)"
                }
            },
            "required": ["city"]
        }
    }
}

# တွက်ချက်မှု tool
CALCULATOR_TOOL = {
    "type": "function",
    "function": {
        "name": "calculate",
        "description": "သင်္ချာတွက်ချက်မှု လုပ်ပါ",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "တွက်ချက်မည့် expression (ဥပမာ: '2 + 3 * 4')"
                }
            },
            "required": ["expression"]
        }
    }
}

# ===== Tool Implementations =====

def get_weather(city: str) -> str:
    """ရာသီဥတု ပြန်ပေးတယ် (demo data)"""
    weather_data = {
        "ရန်ကုန်": {"temp": 32, "condition": "နေပူ", "humidity": 75},
        "မန္တလေး": {"temp": 35, "condition": "အပူချိန်မြင့်", "humidity": 60},
        "နေပြည်တော်": {"temp": 30, "condition": "မိုးအုပ်", "humidity": 80},
        "ပုသိမ်": {"temp": 29, "condition": "မိုးရွာ", "humidity": 85},
    }

    data = weather_data.get(city)
    if data:
        return json.dumps(data, ensure_ascii=False)
    return json.dumps({"error": f"'{city}' ရာသီဥတု ရှာမတွေ့ပါ"}, ensure_ascii=False)

def calculate(expression: str) -> str:
    """သင်္ချာတွက်ချက်မှု လုပ်ပါ"""
    try:
        # security: digits, operators, parentheses, spaces only
        allowed = set("0123456789+-*/().% ")
        if not all(c in allowed for c in expression):
            return json.dumps({"error": "ခွင့်မပြုထားတဲ့ character ပါ"})

        result = eval(expression)  # safe because we validated chars
        return json.dumps({"result": result})
    except Exception as e:
        return json.dumps({"error": str(e)})

# ===== Available tools =====
AVAILABLE_TOOLS = {
    "get_weather": get_weather,
    "calculate": calculate,
}

TOOLS = [WEATHER_TOOL, CALCULATOR_TOOL]

# ===== Agent =====

def agent(user_message: str) -> str:
    """Function calling agent"""

    messages = [
        {"role": "system", "content": "သင်က tool တွေသုံးပြီး ကူညီပေးတဲ့ agent ဖြစ်ပါတယ်။ မြန်မာဘာသာဖြင့် ဖြေပါ။"},
        {"role": "user", "content": user_message}
    ]

    # LLM ကို tool နှင့်အတူ ခေါ်ပါ
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )

    msg = response.choices[0].message

    # Tool call ရှိရင် execute လုပ်ပါ
    if msg.tool_calls:
        messages.append(msg)

        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            print(f"🔧 Tool: {func_name}({args})")

            # Tool execute လုပ်ခြင်း
            if func_name in AVAILABLE_TOOLS:
                result = AVAILABLE_TOOLS[func_name](**args)
            else:
                result = json.dumps({"error": f"Unknown tool: {func_name}"})

            # Result ကို message ထဲ ထည့်ပါ
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

        # Tool results ဖြင့် နောက်ဆုံး response ယူပါ
        final_response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        return final_response.choices[0].message.content

    return msg.content

# ===== Main =====

if __name__ == "__main__":
    print("=" * 50)
    print("🤖 Function Calling Agent")
    print("=" * 50)

    test_messages = [
        "ရန်ကုန်မှာ ရာသီဥတု ဘယ်လိုလဲ",
        "၂၃၄ * ၅၆၇ ဘယ်လောက်လဲ",
        "မန္တလေးနဲ့ ရန်ကုန် ရာသီဥတု နှိုင်းယှဉ်ပေးပါ",
    ]

    for msg in test_messages:
        print(f"\n👤 User: {msg}")
        reply = agent(msg)
        print(f"🤖 Agent: {reply}")
