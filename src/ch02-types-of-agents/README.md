# အခန်း ၂: Agent အမျိုးအစားများ

AI Agent တွေကို အလုပ်လုပ်ပုံအလိုက် အမျိုးအစားခွဲထားပါတယ်။

## ၁. Reactive Agent (တုံ့ပြန်မှု Agent)

Input ရရင် ချက်ချင်းတုံ့ပြန်ပါတယ်။ အတိတ်ကို မမှတ်မိပါဘူး။

```
User: "၂ + ၂ ဘယ်လောက်လဲ"
Agent: "၄"
User: "အဲဒါကို ၃ နဲ့ မြှောက်ပါ" (အရင်စာကို မမှတ်မိ)
Agent: "ဘာကို မြှောက်ရမလဲ မသိပါ"
```

- **ဥပမာ**: ရိုးရှင်းသော chatbot, Siri
- **အားသာချက်**: မြန်ဆန်ခြင်း
- **အားနည်းချက်**: context မရှိခြင်း

## ၂. Deliberative Agent (စဉ်းစားဆုံးဖြတ် Agent)

အစီအစဉ်ချပြီး စနစ်တကျ လုပ်ဆောင်ပါတယ်။

```
User: "Python project တစ်ခု တည်ဆောက်ပေးပါ"
Agent:
  1. လိုအပ်ချက်တွေ စုစည်းတယ်
  2. Project structure ရေးတယ်
  3. Code ရေးတယ်
  4. Test ရေးတယ်
  5. Documentation ရေးတယ်
```

- **ဥပမာ**: Claude, GPT-4 complex tasks
- **အားသာချက်**: ရှုပ်ထွေးတဲ့ အလုပ်တွေကို ကိုင်တွယ်နိုင်ခြင်း
- **အားနည်းချက်**: ပိုကြာခြင်း

## ၃. Autonomous Agent (ကိုယ်ပိုင်ဆုံးဖြတ် Agent)

လူကြီးက ဝင်မပါဘဲ ကိုယ်တိုင် လုပ်ဆောင်ပါတယ်။

```
Task: "Website traffic တိုးအောင် လုပ်ပေးပါ"
Agent:
  - Google Analytics စစ်တယ်
  - SEO audit လုပ်တယ်
  - Content plan ဆွဲတယ်
  - Blog post ရေးတယ်
  - Social media post တွေ schedule လုပ်တယ်
  - Report ပြန်ပေးတယ်
```

- **ဥပမာ**: AutoGPT, Devin (AI programmer)
- **အားသာချက်**: လူ့အင်အား မလိုခြင်း
- **အားနည်းချက်**: ထိန်းချုပ်ရခက်ခြင်း

## ၄. Multi-Agent System (Agent အမျိုးမျိုး ပူးပေါင်း)

Agent အမျိုးမျိုး ပူးပေါင်းလုပ်ဆောင်ခြင်း။

```
User: "App တစ်ခု တည်ဆောက်ပေးပါ"

Manager Agent: အလုပ်ခွဲဝေပေးတယ်
  ├── Designer Agent: UI/UX ဒီဇိုင်း
  ├── Frontend Agent: React code ရေးတယ်
  ├── Backend Agent: API ရေးတယ်
  └── QA Agent: Test ရေးတယ်
```

- **ဥပမာ**: CrewAI, ChatDev
- **အားသာချက်**: ရှုပ်ထွေးတဲ့ project တွေကို ကိုင်တွယ်နိုင်ခြင်း

## ၅. Conversational Agent (စကားပြော Agent)

သဘာဝဘာသာစကားဖြင့် စကားပြောပြီး အလုပ်လုပ်ပါတယ်။

- မေးခွန်းဖြေခြင်း
- အကြံပေးခြင်း
- ဘာသာပြန်ခြင်း
- စာရေးခြင်း

## ၆. Task-Oriented Agent (တာဝန်ဦးတည် Agent)

တိကျတဲ့ တာဝန်တစ်ခုကို ပြီးမြောက်အောင် လုပ်ဆောင်ပါတယ်။

- Data entry agent
- Email sorting agent
- Scheduling agent
- Code review agent

## နှိုင်းယှဉ်ချက်

| အမျိုးအစား | ရှုပ်ထွေးမှု | ကိုယ်ပိုင်လုပ်ဆောင်မှု | အသုံးပြုမှု |
|------------|-----------|-------------------|-----------|
| Reactive | နိမ့် | နိမ့် | ရိုးရှင်း Q&A |
| Deliberative | အလယ် | အလယ် | Project planning |
| Autonomous | မြင့် | မြင့် | Complex automation |
| Multi-Agent | မြင့်ဆုံး | မြင့် | Enterprise |

## လေ့ကျင့်ခန်း

1. သင့်နေ့စဉ်အလုပ်ထဲမှာ Agent အမျိုးအစား ဘယ်ဟာ အသုံးဝင်မလဲ စဉ်းစားပါ
2. Multi-agent system တစ်ခု ဒီဇိုင်းဆွဲကြည့်ပါ
