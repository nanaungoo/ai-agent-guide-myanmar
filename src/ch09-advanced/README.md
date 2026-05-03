# အခန်း ၉: Advanced Topics

Agent ရဲ့ အဆင့်မြင့် အကြောင်းအရာများ။

## RAG (Retrieval Augmented Generation)

Agent က ကိုယ်ပိုင်ဒေတာတွေကို ရှာဖွေပြီး ဖြေပေးတဲ့ နည်းပါ။

```python
import openai
from chromadb import Client

client = openai.OpenAI()
chroma = Client()

# Document ထည့်ခြင်း
collection = chroma.create_collection("my_docs")
collection.add(
    documents=["Rust က memory safe language ပါ", "Python က easy to learn ပါ"],
    ids=["doc1", "doc2"]
)

def rag_agent(question: str) -> str:
    """RAG agent - ဒေတာကနေ ရှာပြီးဖြေပါတယ်"""

    # 1. သက်ဆိုင်တဲ့ document ရှာခြင်း
    results = collection.query(query_texts=[question], n_results=2)
    context = "\n".join(results["documents"][0])

    # 2. Context ဖြင့်ဖြေခြင်း
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": f"ဒေတာကနေ ဖြေပါ:\n{context}"},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content
```

## Agent Memory Architecture

```
┌────────────────────────────────────────┐
│           Memory System                │
├────────────────────────────────────────┤
│  Working Memory (conversation)         │
│  - လက်ရှိ စကားဝိုင်း                    │
├────────────────────────────────────────┤
│  Short-term Memory (session)           │
│  - session တစ်ခုလုံး                   │
├────────────────────────────────────────┤
│  Long-term Memory (vector DB)          │
│  - အတိတ်က အချက်အလက်                   │
│  - user preferences                    │
│  - learned patterns                    │
└────────────────────────────────────────┘
```

## Reflection နှင့် Self-Correction

```python
def reflective_agent(task: str) -> str:
    """ကိုယ့်ကိုယ်ကို ပြန်စစ်ဆေးတဲ့ agent"""

    # Step 1: ပထမ ကြိုးစားခြင်း
    first_attempt = agent(task)

    # Step 2: ပြန်သုံးသပ်ခြင်း
    reflection_prompt = f"""ဒီရလဒ်ကို ပြန်စစ်ဆေးပါ:
Task: {task}
Result: {first_attempt}

ဘာတွေ မှားနေသလဲ? ဘယ်လို တိုးတက်အောင် လုပ်ရမလဲ?"""

    reflection = agent(reflection_prompt)

    # Step 3: တိုးတက်အောင် ပြန်လုပ်ခြင်း
    if "မှား" in reflection or "တိုးတက်" in reflection:
        improved_prompt = f"""ဒီ task ကို ပြန်လုပ်ပါ:
{task}

ဒီ feedback ကို ထည့်စဉ်းစားပါ:
{reflection}"""

        return agent(improved_prompt)

    return first_attempt
```

## Agentic Workflow Patterns

### ၁. Sequential (အစဉ်လိုက်)

```
Task → Agent1 → Agent2 → Agent3 → Result
```

### ၂. Parallel (ပြိုင်တူ)

```
        ┌→ Agent1 →┐
Task →  ├→ Agent2 → ├──→ Merge → Result
        └→ Agent3 →┘
```

### ၃. Conditional (အခြေအနေ)

```
Task → Router → Agent A (if X)
              → Agent B (if Y)
              → Agent C (if Z)
```

### ၄. Loop (ကွင်း)

```
Task → Agent → Check → (not good) → Agent → Check → ... → Result
```

## Evaluation Metrics

| Metric | တိုင်းတာပုံ |
|--------|-----------|
| Task Completion | တာဝန် ပြီးမြောက်မှု % |
| Accuracy | မှန်ကန်မှု |
| Latency | တုံ့ပြန်ချိန် |
| Cost | ကုန်ကျစရိတ် |
| User Satisfaction | အသုံးပြုသူ ကျေနပ်မှု |

## လေ့ကျင့်ခန်း

1. RAG agent တစ်ခုရေးပါ (ChromaDB သုံးပါ)
2. Reflective agent တစ်ခုရေးပါ
3. Parallel workflow pattern တစ်ခု ဒီဇိုင်းဆွဲပါ
