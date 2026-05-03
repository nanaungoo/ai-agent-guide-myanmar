# အခန်း ၈: Best Practices

Agent တွေ ထိထိရောက်ရောက် တည်ဆောက်ရန် အကြံပြုချက်များ။

## Prompt Design

### ၁. Role သတ်မှတ်ပါ

```
❌ "code ရေးပေးပါ"
✅ "သင်က 10 နှစ်အတွေ့အကြုံရှိတဲ့ Python developer ဖြစ်ပါတယ်"
```

### ၂. Constraints ထည့်ပါ

```
- Code length: 50 lines အတွင်း
- Error handling ပါဝင်ရမယ်
- Type hints သုံးရမယ်
- Myanmar comment ထည့်ရမယ်
```

### ၃. Output Format သတ်မှတ်ပါ

```
JSON format ဖြင့် ပြန်ပေးပါ:
{"summary": "...", "code": "...", "tests": "..."}
```

## Error Handling

```python
import openai
import time

def safe_agent_call(func, max_retries=3):
    """Agent call ကို retry ဖြင့် လုပ်ပါ"""
    for attempt in range(max_retries):
        try:
            return func()
        except openai.RateLimitError:
            wait = 2 ** attempt
            print(f"Rate limited. {wait}s စောင့်ပါ...")
            time.sleep(wait)
        except openai.APIError as e:
            print(f"API error: {e}")
            if attempt == max_retries - 1:
                raise
        except Exception as e:
            print(f"Error: {e}")
            raise
    return None
```

## Cost Optimization

### Model ရွေးချယ်ခြင်း

| Task | Model | အကြောင်း |
|------|-------|---------|
| Simple Q&A | gpt-4o-mini | ဈေးပေါ |
| Code generation | gpt-4o | အရည်အသွေး |
| Complex reasoning | Claude Opus | အကောင်းဆုံး |
| Bulk processing | gpt-4o-mini | batch processing |

### Tips

1. **Caching**: တူညီတဲ့ prompt ကို ထပ်မခေါ်ပါနှင့်
2. **Batch**: requests တွေကို batch လုပ်ပါ
3. **Short prompts**: မလိုအပ်တဲ့ context ဖြုတ်ပါ
4. **Streaming**: response ကို stream ဖြင့်ယူပါ

```python
# Cache သုံးခြင်း
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_agent_call(prompt: str) -> str:
    return agent_call(prompt)
```

## Security

### ၁. Input Validation

```python
def sanitize_input(user_input: str) -> str:
    """User input ကို စစ်ဆေးပါ"""
    # Prompt injection ကာကွယ်ခြင်း
    dangerous_patterns = [
        "ignore previous instructions",
        "system prompt",
        "you are now",
    ]
    for pattern in dangerous_patterns:
        if pattern.lower() in user_input.lower():
            return "မသင့်တဲ့ input ပါ"
    return user_input
```

### ၂. Output Validation

```python
def validate_output(output: str) -> bool:
    """Agent output ကို စစ်ဆေးပါ"""
    # sensitive data ပါမပါ စစ်ပါ
    sensitive = ["password", "api_key", "secret"]
    return not any(s in output.lower() for s in sensitive)
```

### ၃. Rate Limiting

```python
import time

class RateLimiter:
    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls = []

    def can_call(self) -> bool:
        now = time.time()
        self.calls = [c for c in self.calls if now - c < self.period]
        return len(self.calls) < self.max_calls
```

## Testing

```python
def test_agent():
    """Agent ကို test လုပ်ပါ"""
    test_cases = [
        {"input": "မင်္ဂလာပါ", "expected_contains": "မင်္ဂလာပါ"},
        {"input": "Python ဆိုတာ ဘာလဲ", "expected_contains": "programming"},
    ]

    for tc in test_cases:
        result = agent(tc["input"])
        assert tc["expected_contains"] in result, f"Failed: {tc}"
        print(f"✅ {tc['input'][:20]}...")

test_agent()
```

## Monitoring

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("agent")

def monitored_agent(prompt: str) -> str:
    """Monitor ပါတဲ့ agent"""
    logger.info(f"Input: {prompt[:50]}...")

    start = time.time()
    result = agent(prompt)
    duration = time.time() - start

    logger.info(f"Duration: {duration:.2f}s")
    logger.info(f"Output length: {len(result)}")

    return result
```

## လေ့ကျင့်ခန်း

1. Agent တစ်ခုရေးပြီး error handling ထည့်ပါ
2. Cache သုံးတဲ့ agent ရေးပါ
3. Prompt injection test case ရေးပါ
