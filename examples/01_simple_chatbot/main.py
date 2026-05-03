# ရိုးရှင်းသော Chatbot
# OpenAI API သုံးပြီး မြန်မာဘာသာ chatbot တစ်ခု

import os
from openai import OpenAI

# API key စစ်ဆေးခြင်း
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("❌ OPENAI_API_KEY environment variable ထည့်ပါ")
    print("   export OPENAI_API_KEY='sk-...'")
    exit(1)

client = OpenAI()

class Chatbot:
    """မြန်မာဘာသာ chatbot"""

    def __init__(self, system_prompt: str = None):
        self.system_prompt = system_prompt or (
            "သင်က မြန်မာဘာသာဖြင့် ဖြေပေးတဲ့ friendly AI assistant ဖြစ်ပါတယ်။"
            "တိကျပြီး အသုံးဝင်တဲ့ အဖြေတွေ ပေးပါ။"
        )
        self.messages = [
            {"role": "system", "content": self.system_prompt}
        ]

    def chat(self, user_input: str) -> str:
        """User message ကို ဖြေပေးပါတယ်"""
        self.messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="gpt-4o-mini",  # ဈေးပေါတဲ့ model
            messages=self.messages,
            max_tokens=500
        )

        reply = response.choices[0].message.content
        self.messages.append({"role": "assistant", "content": reply})
        return reply

def main():
    print("=" * 50)
    print("🇲🇲 မြန်မာ Chatbot")
    print("=" * 50)
    print("'quit' ရိုက်ပြီး ထွက်ပါ\n")

    bot = Chatbot()

    while True:
        user = input("You: ").strip()
        if not user:
            continue
        if user.lower() in ("quit", "exit", "q"):
            print("👋 သုံးပေးလို့ ကျေးဇူးပါ!")
            break

        try:
            reply = bot.chat(user)
            print(f"Bot: {reply}\n")
        except Exception as e:
            print(f"❌ Error: {e}\n")

if __name__ == "__main__":
    main()
