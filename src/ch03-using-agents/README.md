# အခန်း ၃: AI Agent သုံးနည်း

ဒီအခန်းမှာ AI agent တွေကို ဘယ်လိုထိထိရောက်ရောက် သုံးရမလဲ သင်ပေးပါမယ်။

## ChatGPT သုံးနည်း

### အခြေခံ အသုံးပြုခြင်း

1. [chat.openai.com](https://chat.openai.com) သွားပါ
2. Account ဖန်တီးပါ (အခမဲ့ရပါတယ်)
3. စကားစပြောပါ

### ChatGPT ဖြင့် Agent လို သုံးနည်း

```
ပုံမှန်: "Python code ရေးပေးပါ"
Agent လို: "ငါ့အတွက် Python project တစ်ခု တည်ဆောက်ပေးပါ။
requirements.txt, main.py, tests/ folder ပါဝင်ရမယ်။
FastAPI သုံးပြီး CRUD API ဖြစ်ရမယ်။"
```

### Tips

- **System Prompt**: ChatGPT ကို role ပေးပါ ("သင်က senior Python developer ဖြစ်တယ်")
- **Context**: လိုအပ်တဲ့ အချက်အလက်တွေ ထည့်ပေးပါ
- **Iterative**: ပထမရလဒ်ကို ပြင်ခိုင်းပါ

## Claude သုံးနည်း

Claude က code ရေးခြင်းနှင့် ယုတ္တိကျမှုမှာ အထူးကောင်းမွန်ပါတယ်။

### Claude Projects

1. [claude.ai](https://claude.ai) သွားပါ
2. Project တစ်ခုဖန်တီးပါ
3. Project instructions ထည့်ပါ
4. Files upload လုပ်ပါ (reference အဖြစ်)

### Claude Code (Terminal Agent)

```bash
# Claude Code install
npm install -g @anthropic-ai/claude-code

# Terminal မှာ agent လို သုံးခြင်း
claude "ဒီ project ကို refactor လုပ်ပေးပါ"
claude "bug ရှာပြီး fix လုပ်ပေးပါ"
```

## Google Gemini သုံးနည်း

- [gemini.google.com](https://gemini.google.com)
- Google services နှင့် integration ကောင်းမွန်ခြင်း
- Image understanding စွမ်းရည်

## Prompt Engineering Basics

### ၁. Clear Instructions (ရှင်းလင်းတဲ့ ညွှန်ကြားချက်)

❌ "code ရေးပေးပါ"
✅ "Python ဖြင့် CSV ဖိုင်ဖတ်ပြီး average တွက်ပေးတဲ့ function ရေးပေးပါ"

### ၂. Context (နောက်ခံ)

❌ "bug ရှာပေးပါ"
✅ "ဒီ React component မှာ state update ပြီးရင် UI refresh မဖြစ်ပါ။ useState သုံးထားပါတယ်"

### ၃. Output Format (ထွက်ပေါက်ပုံစံ)

```
JSON format ဖြင့် ပြန်ပေးပါ:
{
  "summary": "...",
  "key_points": [...],
  "action_items": [...]
}
```

### ၄. Few-shot Examples (ဥပမာ)

```
Input: "မိုးရွာတယ်" → Output: " rainy"
Input: "နေပူတယ်" → Output: "☀️ sunny"
Input: "လေတိုက်တယ်" → Output: ???
```

### ၅. Chain of Thought (အဆင့်ဆင့် စဉ်းစားခြင်း)

```
ဒီပြဿနာကို အဆင့်ဆင့် ဖြေရှင်းပါ:
1. ပထမ ဘာလိုအပ်သလဲ ဆန်းစစ်ပါ
2. ပြီးရင် ဘယ်လို approach ယူမလဲ ဆုံးဖြတ်ပါ
3. နောက်ဆုံး code ရေးပါ
```

## Common Mistakes

1. **Prompt တိုလွန်းခြင်း** - အချက်အလက် မပေးဘဲ မေးခြင်း
2. **Role မပေးခြင်း** - Agent ကို identity မပေးခြင်း
3. **တစ်ခါတည်း ပြီးမြောက်လိုခြင်း** - Iterative မလုပ်ခြင်း
4. **Output မစစ်ဆေးခြင်း** - AI ရဲ့ အဖြေကို မစစ်ဘဲ ယုံခြင်း

## လေ့ကျင့်ခန်း

1. ChatGPT မှာ agent လို prompt တစ်ခုရေးပြီး test လုပ်ကြည့်ပါ
2. Claude မှာ code review agent prompt ရေးပါ
3. Few-shot example prompt တစ်ခုရေးပါ
