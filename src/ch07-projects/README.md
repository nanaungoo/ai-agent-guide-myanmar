# အခန်း ၇: Practical Projects

လက်တွေ့ project များဖြင့် agent တည်ဆောက်ပါမည်။

## Project ၁: Simple Chatbot

```python
import openai

client = openai.OpenAI()

class Chatbot:
    def __init__(self, system_prompt: str):
        self.messages = [
            {"role": "system", "content": system_prompt}
        ]

    def chat(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=self.messages
        )

        reply = response.choices[0].message.content
        self.messages.append({"role": "assistant", "content": reply})
        return reply

# သုံးခြင်း
bot = Chatbot("သင်က မြန်မာဘာသာဖြင့် ဖြေပေးတဲ့ friendly chatbot ဖြစ်ပါတယ်")
while True:
    user = input("You: ")
    if user.lower() == "quit":
        break
    print(f"Bot: {bot.chat(user)}")
```

## Project ၂: Research Agent

```python
import openai

client = openai.OpenAI()

def research_agent(topic: str) -> str:
    """သုတေသနလုပ်ပေးတဲ့ agent"""

    # Step 1: ခေါင်းစဉ်ခွဲခြားခြင်း
    outline_prompt = f"'{topic}' အကြောင်း သုတေသန outline ရေးပေးပါ"
    outline = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": outline_prompt}]
    ).choices[0].message.content

    # Step 2: အပိုင်းတစ်ခုချင်း ရေးခြင်း
    sections = outline.split("\n")
    full_report = f"# {topic}\n\n"

    for section in sections:
        if section.strip():
            section_prompt = f"'{section}' အကြောင်း အသေးစိတ်ရေးပေးပါ"
            content = client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": section_prompt}]
            ).choices[0].message.content
            full_report += f"{content}\n\n"

    # Step 3: အကျဉ်းချုပ်
    summary_prompt = f"ဒီ report ကို အကျဉ်းချုပ်ပေးပါ:\n{full_report[:2000]}"
    summary = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": summary_prompt}]
    ).choices[0].message.content

    return f"## အကျဉ်းချုပ်\n{summary}\n\n## အပြည့်အစုံ\n{full_report}"

print(research_agent("AI Agent ရဲ့ အနာဂတ်"))
```

## Project ၃: Code Assistant Agent

```python
import openai
import subprocess

client = openai.OpenAI()

def code_assistant(task: str) -> str:
    """Code ရေးပေးပြီး test လုပ်ပေးတဲ့ agent"""

    # Code ရေးခြင်း
    code_prompt = f"""ဒီ task အတွက် Python code ရေးပေးပါ:
{task}

Requirements:
- Function ရေးပါ
- docstring ထည့်ပါ
- error handling ထည့်ပါ
- type hints သုံးပါ"""

    code = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": code_prompt}]
    ).choices[0].message.content

    # Code extract လုပ်ခြင်း
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0]

    # Code ကို test ခြင်း
    with open("temp_code.py", "w") as f:
        f.write(code)

    result = subprocess.run(
        ["python3", "temp_code.py"],
        capture_output=True, text=True, timeout=10
    )

    if result.returncode == 0:
        return f"✅ Code ရေးပြီးပါပြီ:\n```python\n{code}\n```\n\nOutput: {result.stdout}"
    else:
        # Fix လုပ်ခြင်း
        fix_prompt = f"ဒီ code မှာ error ရှိပါတယ်။ fix လုပ်ပေးပါ:\n{code}\n\nError: {result.stderr}"
        fixed = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": fix_prompt}]
        ).choices[0].message.content
        return f"🔧 Fixed:\n{fixed}"
```

## Project ၄: Data Analysis Agent

```python
import pandas as pd
import openai

client = openai.OpenAI()

def data_agent(csv_path: str, question: str) -> str:
    """Data ခွဲခြမ်းစိတ်ဖြာပေးတဲ့ agent"""

    # Data ဖတ်ခြင်း
    df = pd.read_csv(csv_path)
    data_info = f"Columns: {list(df.columns)}\nShape: {df.shape}\nSample:\n{df.head().to_string()}"

    # Analysis code ရေးခြင်း
    prompt = f"""ဒီ data ကို ခွဲခြမ်းစိတ်ဖြာပေးပါ:
{data_info}

မေးခွန်း: {question}

Python pandas code ရေးပေးပါ (result variable ထဲမှာ ရလဒ်ထည့်ပါ)"""

    code = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content

    # Code run ခြင်း
    if "```python" in code:
        code = code.split("```python")[1].split("```")[0]

    exec_globals = {"df": df, "pd": pd}
    exec(code, exec_globals)

    return str(exec_globals.get("result", "ရလဒ် မရှိပါ"))
```

## Project ၅: Multi-Agent System

```python
import openai

client = openai.OpenAI()

class Agent:
    def __init__(self, name: str, role: str, system_prompt: str):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt

    def execute(self, task: str) -> str:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": task}
            ]
        )
        return response.choices[0].message.content

class ManagerAgent:
    def __init__(self):
        self.agents = {
            "researcher": Agent("researcher", "သုတေသန", "သတင်းအချက်အလက် ရှာဖွေပါ"),
            "writer": Agent("writer", "စာရေးဆရာ", "ဆောင်းပါးရေးပါ"),
            "reviewer": Agent("reviewer", "ပြန်လည်စစ်ဆေး", "စာပိုဒ်ကို ပြန်လည်သုံးသပ်ပါ"),
        }

    def run(self, task: str) -> str:
        # 1. သုတေသန
        research = self.agents["researcher"].execute(task)

        # 2. ရေးသားခြင်း
        article = self.agents["writer"].execute(
            f"ဒီသုတေသနကို ဆောင်းပါးရေးပါ:\n{research}"
        )

        # 3. ပြန်လည်စစ်ဆေးခြင်း
        review = self.agents["reviewer"].execute(
            f"ဒီဆောင်းပါးကို review လုပ်ပေးပါ:\n{article}"
        )

        return f"## ဆောင်းပါး\n{article}\n\n## Review\n{review}"

# သုံးခြင်း
manager = ManagerAgent()
print(manager.run("AI က မြန်မာနိုင်ငံကို ဘယ်လိုပြောင်းလဲနိုင်မလဲ"))
```

## လေ့ကျင့်ခန်း

1. Chatbot မှာ tool calling ထည့်ပါ
2. Research agent မှာ web search tool ထည့်ပါ
3. Multi-agent system မှာ agent အသစ်ထည့်ပါ
