# ReAct Agent
# Think → Act → Observe pattern

import os
import json
from openai import OpenAI

client = OpenAI()

# ===== Tools =====

def search(query: str) -> str:
    """ရှာဖွေခြင်း (demo)"""
    db = {
        "python": "Python က high-level programming language ပါ။ Guido van Rossum က ၁၉၉၁ မှာ ဖန်တီးပါတယ်။",
        "rust": "Rust က system programming language ပါ။ Mozilla က ဖန်တီးပြီး memory safety ကို အာရုံစိုက်ပါတယ်။",
        "javascript": "JavaScript က web development မှာ အသုံးအများဆုံး language ပါ။",
    }
    for key, val in db.items():
        if key in query.lower():
            return val
    return f"'{query}' ရှာမတွေ့ပါ"

def calculate(expression: str) -> str:
    """တွက်ချက်ခြင်း"""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

TOOLS = {
    "search": search,
    "calculate": calculate,
}

TOOL_DESCRIPTIONS = """Tools:
- search(query): အချက်အလက် ရှာဖွေပါ
- calculate(expression): သင်္ချာတွက်ပါ"""

# ===== ReAct Agent =====

def react_agent(task: str, max_steps: int = 5) -> str:
    """ReAct pattern agent"""

    system_prompt = f"""သင်က ReAct agent ဖြစ်ပါတယ်။
အဆင့်ဆင့် စဉ်းစားပြီး အလုပ်လုပ်ပါ။

{TOOL_DESCRIPTIONS}

Format ကို တိတိကျကျ လိုက်နာပါ:

Thought: [ဘာလုပ်ရမလဲ စဉ်းစားပါ]
Action: tool_name(arguments)
PAUSE

Observation: [tool result ဒီမှာ ထည့်ပေးပါ]
... (repeat until done)

Final Answer: [နောက်ဆုံး အဖြေ]"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task}
    ]

    for step in range(max_steps):
        print(f"\n--- Step {step + 1} ---")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            stop=["PAUSE"],
            max_tokens=300
        )

        output = response.choices[0].message.content
        print(output)

        # Final Answer ရှိရင် ပြီးပြီ
        if "Final Answer:" in output:
            return output.split("Final Answer:")[-1].strip()

        # Action ရှိရင် tool execute လုပ်ပါ
        if "Action:" in output:
            action_line = [l for l in output.split("\n") if l.startswith("Action:")]
            if action_line:
                action = action_line[0].replace("Action:", "").strip()

                # Parse: tool_name(args)
                if "(" in action and ")" in action:
                    tool_name = action.split("(")[0].strip()
                    args_str = action.split("(", 1)[1].rsplit(")", 1)[0].strip('"').strip("'")

                    if tool_name in TOOLS:
                        result = TOOLS[tool_name](args_str)
                    else:
                        result = f"Unknown tool: {tool_name}"

                    print(f"Observation: {result}")

                    messages.append({"role": "assistant", "content": output})
                    messages.append({"role": "user", "content": f"Observation: {result}"})
                    continue

        # ဆက်လုပ်ပါ
        messages.append({"role": "assistant", "content": output})
        messages.append({"role": "user", "content": "ဆက်လုပ်ပါ"})

    return "အဆင့် ကုန်သွားပါပြီ - အဖြေ မရပါ"

# ===== Main =====

if __name__ == "__main__":
    print("=" * 50)
    print("🔄 ReAct Agent (Think → Act → Observe)")
    print("=" * 50)

    tasks = [
        "Python ဆိုတာ ဘာလဲ ရှာပြီး အကျဉ်းချုပ်ပြောပြပါ",
        "၁၂၃ * ၄၅၆ ဘယ်လောက်လဲ တွက်ပြီး ပြောပြပါ",
    ]

    for task in tasks:
        print(f"\n👤 Task: {task}")
        result = react_agent(task)
        print(f"\n✅ Result: {result}")
