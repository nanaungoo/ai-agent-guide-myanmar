# အခန်း ၄: Agent တည်ဆောက်ခြင်း

ဒီအခန်းမှာ Python ဖြင့် AI Agent တစ်ခု တည်ဆောက်ပါမည်။

## OpenAI API Setup

```bash
pip install openai
export OPENAI_API_KEY="sk-..."
```

## ရိုးရှင်းသော Agent

```python
import openai

client = openai.OpenAI()

def simple_agent(user_message: str) -> str:
    """ရိုးရှင်းသော agent - မေးခွန်းဖြေပေးတယ်"""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "သင်က ကူညီရန် အသင့်ရှိတဲ့ AI assistant ဖြစ်ပါတယ်။"},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content

# သုံးကြည့်ပါ
print(simple_agent("မြန်မာနိုင်ငံရဲ့ မြို့တော် ဘယ်မြို့လဲ"))
```

## Function Calling Agent

Agent က tools တွေကို ခေါ်သုံးနိုင်ပါတယ်။

```python
import json
import openai

client = openai.OpenAI()

# Tool definitions
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "မြို့တစ်ခုရဲ့ ရာသီဥတု ရယူပါ",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "မြို့အမည်"
                    }
                },
                "required": ["city"]
            }
        }
    }
]

# Tool implementation
def get_weather(city: str) -> str:
    """ရာသီဥတု ပြန်ပေးတယ် (demo)"""
    weather_data = {
        "ရန်ကုန်": "☀️ 32°C, နေပူ",
        "မန္တလေး": "🌤 35°C, အပူချိန်မြင့်",
        "နေပြည်တော်": "☁️ 30°C, မိုးအုပ်",
    }
    return weather_data.get(city, "မသိပါ")

def agent_with_tools(user_message: str) -> str:
    """Tool သုံးတဲ့ agent"""
    messages = [
        {"role": "system", "content": "သင်က ရာသီဥတု agent ဖြစ်ပါတယ်။"},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    # Tool call ရှိရင် execute လုပ်ပါ
    msg = response.choices[0].message

    if msg.tool_calls:
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)

            if func_name == "get_weather":
                result = get_weather(args["city"])

                # result ကို message ထဲ ထည့်ပြီး ပြန်မေးပါ
                messages.append(msg)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        # tool result ပါတဲ့ response ပြန်ယူပါ
        final = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )
        return final.choices[0].message.content

    return msg.content

# သုံးကြည့်ပါ
print(agent_with_tools("ရန်ကုန်မှာ ရာသီဥတု ဘယ်လိုလဲ"))
```

## ReAct Agent (Think → Act → Observe)

```python
import openai
import json

client = openai.OpenAI()

def react_agent(task: str, max_steps: int = 5) -> str:
    """ReAct pattern: Think → Act → Observe → Repeat"""

    system_prompt = """သင်က ReAct agent ဖြစ်ပါတယ်။
အဆင့်ဆင့် စဉ်းစားပြီး အလုပ်လုပ်ပါ။

Format:
Thought: ဘာလုပ်ရမလဲ စဉ်းစားပါ
Action: [tool_name(args)]
Observation: result ကို ကြည့်ပါ
... (repeat)
Final Answer: နောက်ဆုံး အဖြေ"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task}
    ]

    for step in range(max_steps):
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        output = response.choices[0].message.content
        print(f"Step {step + 1}:\n{output}\n")

        if "Final Answer:" in output:
            return output.split("Final Answer:")[-1].strip()

        messages.append({"role": "assistant", "content": output})
        messages.append({"role": "user", "content": "ဆက်လုပ်ပါ"})

    return "အဆင့် ကုန်သွားပါပြီ"

# သုံးကြည့်ပါ
result = react_agent("မြန်မာနိုင်ငံရဲ့ လူဦးရေ ဘယ်လောက်လဲ")
```

## Memory ပါတဲ့ Agent

```python
class MemoryAgent:
    """မှတ်ဉာဏ်ပါတဲ့ agent"""

    def __init__(self):
        self.client = openai.OpenAI()
        self.conversation_history = []
        self.long_term_memory = []

    def chat(self, message: str) -> str:
        # စကားဝိုင်းမှတ်တမ်းထဲ ထည့်ပါ
        self.conversation_history.append({
            "role": "user",
            "content": message
        })

        # Memory ထဲက အရေးကြီးအချက်တွေ ယူပါ
        memory_context = ""
        if self.long_term_memory:
            memory_context = "မှတ်ဉာဏ်:\n" + "\n".join(
                f"- {m}" for m in self.long_term_memory
            )

        messages = [
            {"role": "system", "content": f"သင်က memory ရှိတဲ့ agent ဖြစ်ပါတယ်။\n{memory_context}"},
            *self.conversation_history
        ]

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=messages
        )

        reply = response.choices[0].message.content

        # assistant reply ကိုလည်း မှတ်ထားပါ
        self.conversation_history.append({
            "role": "assistant",
            "content": reply
        })

        # အရေးကြီးအချက်ကို long-term memory ထဲ ထည့်ပါ
        if "မှတ်ထားပါ" in message or "remember" in message.lower():
            self.long_term_memory.append(message)

        return reply

# သုံးကြည့်ပါ
agent = MemoryAgent()
print(agent.chat("ငါ့နာမည်က မောင်ပါ"))
print(agent.chat("ငါ့နာမည် ဘာလဲ"))
```

## လေ့ကျင့်ခန်း

1. Function calling agent မှာ calculator tool ထည့်ပါ
2. MemoryAgent မှာ vector database (FAISS) သုံးပြီး long-term memory တိုးပါ
3. ReAct agent မှာ web search tool ထည့်ပါ
