# AI Agent သင်ယူလမ်းညွှန် - Myanmar Edition 🤖

> AI Agent ဆိုတာဘာလဲ၊ ဘယ်လိုသုံးရလဲ၊ ဘယ်လိုတည်ဆောက်ရလဲ စသည်ဖြင့် လေ့လာနိုင်ပါတယ်။

## မာတိကာ

| အခန်း | ခေါင်းစဉ် | အကြောင်းအရာ |
|-------|----------|--------------|
| ၁ | [AI Agent ဆိုတာဘာလဲ](src/ch01-what-is-agent/README.md) | LLM, Agent vs Chatbot, Agent architecture |
| ၂ | [Agent အမျိုးအစားများ](src/ch02-types-of-agents/README.md) | Reactive, Deliberative, Autonomous, Multi-agent |
| ၃ | [AI Agent သုံးနည်း](src/ch03-using-agents/README.md) | ChatGPT, Claude, Gemini, Prompt engineering |
| ၄ | [Agent တည်ဆောက်ခြင်း](src/ch04-building-agents/README.md) | Python, OpenAI API, Function calling, ReAct |
| ၅ | [Agent Frameworks](src/ch05-frameworks/README.md) | LangChain, CrewAI, AutoGPT, OpenAI Assistants |
| ၆ | [Tools နှင့် Integration](src/ch06-tools-integration/README.md) | Web search, Code exec, Database, MCP |
| ၇ | [Practical Projects](src/ch07-projects/README.md) | Chatbot, Research agent, Code assistant |
| ၈ | [Best Practices](src/ch08-best-practices/README.md) | Prompt design, Security, Cost optimization |
| ၉ | [Advanced Topics](src/ch09-advanced/README.md) | RAG, Fine-tuning, Memory, Agentic workflows |
| ၁၀ | [အနာဂတ်](src/ch10-future/README.md) | AGI, Agent economy, Myanmar context |

## Code Examples

```
examples/
├── 01_simple_chatbot/main.py      # ရိုးရှင်းသော chatbot
├── 02_function_calling/main.py    # Function calling
├── 03_tool_use/main.py            # Tool use pattern
├── 04_memory_agent/main.py        # Memory ပါတဲ့ agent
├── 05_react_agent/main.py         # ReAct pattern
└── 06_multi_agent/main.py         # Multi-agent system
```

## စတင်ခြင်း

```bash
# repo ကူးယူပါ
git clone <repo-url>
cd ai-agent-guide-myanmar

# Python examples run ရန်
pip install openai anthropic
export OPENAI_API_KEY="your-key"

# mdBook ဖြင့်ဖတ်ရန်
cargo install mdbook
mdbook serve
```

## License

MIT
