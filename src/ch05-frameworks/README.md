# အခန်း ၅: Agent Frameworks

Agent တည်ဆောက်ရန် framework အမျိုးမျိုး ရှိပါတယ်။

## LangChain

Agent တည်ဆောက်ရန် အသုံးအများဆုံး framework ပါ။

```bash
pip install langchain langchain-openai
```

```python
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool
from langchain import hub

# LLM setup
llm = ChatOpenAI(model="gpt-4o")

# Tools သတ်မှတ်ခြင်း
def search_web(query: str) -> str:
    """ဝဘ်မှာ ရှာပါ"""
    return f"ရှာဖွေရလဒ်: {query}"

tools = [
    Tool(name="Search", func=search_web, description="ဝဘ်မှာ ရှာပါ"),
]

# Agent ဖန်တီးခြင်း
prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# run
result = executor.invoke({"input": "မြန်မာနိုင်ငံရဲ့ GDP ဘယ်လောက်လဲ"})
print(result["output"])
```

## LangGraph

ရှုပ်ထွေးတဲ့ agent workflows တွေအတွက် graph-based approach ပါ။

```bash
pip install langgraph
```

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

# State သတ်မှတ်ခြင်း
class AgentState(TypedDict):
    input: str
    thought: str
    action: str
    result: str
    output: str

# Nodes
def think(state: AgentState) -> AgentState:
    """စဉ်းစားပါ"""
    return {"thought": f"'{state['input']}' အတွက် ဘာလုပ်ရမလဲ..."}

def act(state: AgentState) -> AgentState:
    """လုပ်ဆောင်ပါ"""
    return {"action": "search", "result": "ရလဒ်တွေ့ပြီ"}

def respond(state: AgentState) -> AgentState:
    """ဖြေပါ"""
    return {"output": f"အဖြေ: {state['result']}"}

# Graph တည်ဆောက်ခြင်း
workflow = StateGraph(AgentState)
workflow.add_node("think", think)
workflow.add_node("act", act)
workflow.add_node("respond", respond)

workflow.set_entry_point("think")
workflow.add_edge("think", "act")
workflow.add_edge("act", "respond")
workflow.add_edge("respond", END)

app = workflow.compile()

# run
result = app.invoke({"input": "Python project တစ်ခု တည်ဆောက်ပါ"})
print(result["output"])
```

## CrewAI

Multi-agent system တည်ဆောက်ရန် အကောင်းဆုံးပါ။

```bash
pip install crewai crewai-tools
```

```python
from crewai import Agent, Task, Crew

# Agent များ သတ်မှတ်ခြင်း
researcher = Agent(
    role="သုတေသနပညာရှင်",
    goal="အချက်အလက်တွေ ရှာဖွေပါ",
    backstory="သင်က အတွေ့အကြုံရှိတဲ့ researcher ဖြစ်ပါတယ်",
    llm="gpt-4o"
)

writer = Agent(
    role="စာရေးဆရာ",
    goal="သုတေသနရလဒ်တွေကို ဆောင်းပါးရေးပါ",
    backstory="သင်က ကျွမ်းကျင်တဲ့ writer ဖြစ်ပါတယ်",
    llm="gpt-4o"
)

# Task များ သတ်မှတ်ခြင်း
research_task = Task(
    description="AI agent အကြောင်း သုတေသနလုပ်ပါ",
    expected_output="အကျဉ်းချုပ် အစီရင်ခံစာ",
    agent=researcher
)

writing_task = Task(
    description="သုတေသနရလဒ်ကို ဆောင်းပါးရေးပါ",
    expected_output="Myanmar ဘာသာ ဆောင်းပါး",
    agent=writer,
    context=[research_task]
)

# Crew ဖွဲ့ပြီး run လုပ်ခြင်း
crew = Crew(
    agents=[researcher, writer],
    tasks=[research_task, writing_task],
    verbose=True
)

result = crew.kickoff()
print(result)
```

## OpenAI Assistants API

OpenAI ရဲ့ built-in agent system ပါ။

```python
from openai import OpenAI
client = OpenAI()

# Assistant ဖန်တီးခြင်း
assistant = client.beta.assistants.create(
    name="Myanmar Code Helper",
    instructions="သင်က မြန်မာ developer တွေကို ကူညီပေးတဲ့ assistant ဖြစ်ပါတယ်",
    model="gpt-4o",
    tools=[{"type": "code_interpreter"}]
)

# Thread ဖန်တီးခြင်း
thread = client.beta.threads.create()

# Message ပို့ခြင်း
client.beta.threads.messages.create(
    thread_id=thread.id,
    role="user",
    content="Fibonacci function ရေးပေးပါ"
)

# Run လုပ်ခြင်း
run = client.beta.threads.runs.create_and_poll(
    thread_id=thread.id,
    assistant_id=assistant.id
)

# ရလဒ်ယူခြင်း
messages = client.beta.threads.messages.list(thread_id=thread.id)
print(messages.data[0].content[0].text.value)
```

## နှိုင်းယှဉ်ချက်

| Framework | အသုံးပြုမှု | လွယ်ကူမှု | စွမ်းရည် |
|-----------|-----------|---------|---------|
| LangChain | General agent | ★★★☆☆ | ★★★★☆ |
| LangGraph | Complex workflow | ★★☆☆☆ | ★★★★★ |
| CrewAI | Multi-agent | ★★★★☆ | ★★★☆☆ |
| OpenAI Assistants | OpenAI ecosystem | ★★★★★ | ★★★☆☆ |

## လေ့ကျင့်ခန်း

1. LangChain agent တစ်ခုရေးပြီး calculator tool ထည့်ပါ
2. CrewAI ဖြင့် research + write agent ၂ ခုဖွဲ့ပါ
3. LangGraph ဖြင့် conditional edge ပါတဲ့ workflow ရေးပါ
