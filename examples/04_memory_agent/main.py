# Memory Agent
# မှတ်ဉာဏ်ပါတဲ့ agent - စကားဝိုင်းမှတ်တမ်း ထားပေးတယ်

import os
import json
from datetime import datetime
from openai import OpenAI

client = OpenAI()

class MemoryAgent:
    """မှတ်ဉာဏ်ပါတဲ့ agent"""

    def __init__(self):
        # စကားဝိုင်းမှတ်တမ်း (short-term memory)
        self.conversation_history = []

        # အရေးကြီးအချက်များ (long-term memory)
        self.facts = []

        # User profile
        self.user_profile = {}

    def _get_system_prompt(self) -> str:
        """System prompt ဖန်တီးခြင်း"""
        profile_info = ""
        if self.user_profile:
            profile_info = "\nUser Profile:\n" + "\n".join(
                f"- {k}: {v}" for k, v in self.user_profile.items()
            )

        facts_info = ""
        if self.facts:
            facts_info = "\nမှတ်ဉာဏ်:\n" + "\n".join(
                f"- {f}" for f in self.facts[-10:]  # နောက်ဆုံး ၁၀ ခုပဲ
            )

        return f"""သင်က မှတ်ဉာဏ်ရှိတဲ့ AI assistant ဖြစ်ပါတယ်။
မြန်မာဘာသာဖြင့် ဖြေပါ။
User ပြောတဲ့ အရေးကြီးအချက်တွေကို မှတ်ထားပါ။
{profile_info}
{facts_info}"""

    def _extract_info(self, message: str) -> None:
        """User message ထဲက အချက်အလက်တွေ ထုတ်ယူခြင်း"""
        # ရိုးရှင်းတဲ့ extraction (real app မှာ NLP သုံးပါ)
        lowered = message.lower()

        # နာမည်
        if "ငါ့နာမည်" in message or "ကျွန်တော့်နာမည်" in message or "ကျွန်မနာမည်" in message:
            parts = message.split("က")
            if len(parts) > 1:
                name = parts[-1].strip().rstrip("ပါ").strip()
                self.user_profile["name"] = name
                self.facts.append(f"နာမည်: {name}")

        # အလုပ်
        if "အလုပ်" in message and ("လုပ်" in message or "ဖြစ်" in message):
            self.facts.append(f"အလုပ်: {message}")

        # ကြိုက်/မကြိုက်
        if "ကြိုက်တယ်" in message or "ကြိုက်ပါတယ်" in message:
            self.facts.append(f"ကြိုက်တာ: {message}")

        # "မှတ်ထားပါ" ပါရင် အထူးမှတ်ပါ
        if "မှတ်ထားပါ" in message or "remember" in lowered:
            self.facts.append(message.replace("မှတ်ထားပါ", "").strip())

    def chat(self, user_input: str) -> str:
        """User message ကို ဖြေပေးပါတယ်"""

        # အချက်အလက် ထုတ်ယူပါ
        self._extract_info(user_input)

        # Message history ထည့်ပါ
        self.conversation_history.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().isoformat()
        })

        # Messages ပြင်ဆင်ခြင်း
        messages = [
            {"role": "system", "content": self._get_system_prompt()},
            # နောက်ဆုံး message 10 ခုပဲ ထည့်ပါ (token ချွေတာရန်)
            *[{"role": m["role"], "content": m["content"]}
              for m in self.conversation_history[-10:]]
        ]

        # LLM ခေါ်ပါ
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            max_tokens=500
        )

        reply = response.choices[0].message.content

        # Assistant reply ကိုလည်း မှတ်ထားပါ
        self.conversation_history.append({
            "role": "assistant",
            "content": reply,
            "timestamp": datetime.now().isoformat()
        })

        return reply

    def get_memory_summary(self) -> str:
        """မှတ်ဉာဏ် အကျဉ်းချုပ် ပြပါ"""
        summary = "📝 မှတ်ဉာဏ်:\n"
        if self.user_profile:
            summary += "\nUser Profile:\n"
            for k, v in self.user_profile.items():
                summary += f"  - {k}: {v}\n"
        if self.facts:
            summary += "\nFacts:\n"
            for f in self.facts:
                summary += f"  - {f}\n"
        if not self.user_profile and not self.facts:
            summary += "  (မှတ်ဉာဏ် မရှိသေးပါ)\n"
        return summary

# ===== Main =====

if __name__ == "__main__":
    print("=" * 50)
    print("🧠 Memory Agent")
    print("=" * 50)
    print("Commands: 'memory' = မှတ်ဉာဏ်ပြ, 'quit' = ထွက်\n")

    agent = MemoryAgent()

    while True:
        user = input("You: ").strip()
        if not user:
            continue
        if user.lower() in ("quit", "exit", "q"):
            print("👋 ကျေးဇူးပါ!")
            break
        if user.lower() == "memory":
            print(agent.get_memory_summary())
            continue

        try:
            reply = agent.chat(user)
            print(f"Bot: {reply}\n")
        except Exception as e:
            print(f"❌ Error: {e}\n")
