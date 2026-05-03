# Multi-Agent System
# Agent အမျိုးမျိုး ပူးပေါင်းလုပ်ဆောင်ခြင်း

import os
from openai import OpenAI

client = OpenAI()

class Agent:
    """အခြေခံ Agent class"""

    def __init__(self, name: str, role: str, system_prompt: str):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt

    def execute(self, task: str, context: str = "") -> str:
        """Task ကို execute လုပ်ပါ"""
        full_prompt = task
        if context:
            full_prompt = f"Context:\n{context}\n\nTask: {task}"

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": full_prompt}
            ],
            max_tokens=800
        )

        result = response.choices[0].message.content
        print(f"  [{self.name}] ပြီးပြီ ({len(result)} chars)")
        return result


class ManagerAgent:
    """Agent များကို စီမံခန့်ခွဲသော Manager"""

    def __init__(self):
        self.agents = {}
        self._setup_agents()

    def _setup_agents(self):
        """Agent များ ဖန်တီးခြင်း"""

        # သုတေသန agent
        self.agents["researcher"] = Agent(
            name="Researcher",
            role="သုတေသနပညာရှင်",
            system_prompt=(
                "သင်က သုတေသနပညာရှင်ဖြစ်ပါတယ်။ "
                "အချက်အလက်တွေကို စနစ်တကျ ရှာဖွေပြီး အကျဉ်းချုပ်ပေးပါ။ "
                "မြန်မာဘာသာဖြင့် ရေးပါ။"
            )
        )

        # စာရေးဆရာ agent
        self.agents["writer"] = Agent(
            name="Writer",
            role="စာရေးဆရာ",
            system_prompt=(
                "သင်က ကျွမ်းကျင်တဲ့ မြန်မာစာရေးဆရာဖြစ်ပါတယ်။ "
                "သုတေသနအချက်အလက်တွေကို ဖတ်ရလွယ်တဲ့ ဆောင်းပါးအဖြစ် ပြောင်းပေးပါ။ "
                "ခေါင်းစဉ်, အပိုဒ်ခွဲ, အကျဉ်းချုပ် ပါဝင်ရမယ်။"
            )
        )

        # Reviewer agent
        self.agents["reviewer"] = Agent(
            name="Reviewer",
            role="ပြန်လည်စစ်ဆေးသူ",
            system_prompt=(
                "သင်က editor/reviewer ဖြစ်ပါတယ်။ "
                "စာပိုဒ်ကို စစ်ဆေးပြီး တိုးတက်ရန် အကြံပြုပေးပါ။ "
                "သဒ္ဒါ, အကြောင်းအရာ, ဖတ်ရလွယ်မှု စသည်ဖြင့် စစ်ဆေးပါ။"
            )
        )

        # Summary agent
        self.agents["summarizer"] = Agent(
            name="Summarizer",
            role="အကျဉ်းချုပ်သူ",
            system_prompt=(
                "သင်က အကျဉ်းချုပ်ကျွမ်းကျင်သူဖြစ်ပါတယ်။ "
                "ရှည်လျားတဲ့ စာသားကို အဓိကအချက်တွေပဲ ထုတ်ပြီး အကျဉ်းချုပ်ပါ။ "
                "bullet points သုံးပါ။"
            )
        )

    def run_pipeline(self, topic: str) -> str:
        """Sequential pipeline: Research → Write → Review → Summary"""

        print(f"\n📋 Topic: {topic}")
        print("=" * 50)

        # Step 1: သုတေသန
        print("\n🔍 Step 1: သုတေသန...")
        research = self.agents["researcher"].execute(
            f"'{topic}' အကြောင်း သုတေသနလုပ်ပါ။ အချက်အလက် ၅ ခု ရှာပါ။"
        )

        # Step 2: ရေးသားခြင်း
        print("\n✍️ Step 2: ဆောင်းပါးရေးခြင်း...")
        article = self.agents["writer"].execute(
            f"ဒီသုတေသနကို ဆောင်းပါးရေးပါ။ ခေါင်းစဉ်၊ အပိုဒ် ၃ ပိုဒ်၊ အကျဉ်းချုပ်ပါဝင်ရမယ်။",
            context=research
        )

        # Step 3: Review
        print("\n🔎 Step 3: ပြန်လည်စစ်ဆေးခြင်း...")
        review = self.agents["reviewer"].execute(
            "ဒီဆောင်းပါးကို review လုပ်ပြီး တိုးတက်ရန် အကြံပြုပေးပါ။",
            context=article
        )

        # Step 4: ပြင်ဆင်ခြင်း (review feedback ဖြင့်)
        print("\n🔧 Step 4: ပြင်ဆင်ခြင်း...")
        final_article = self.agents["writer"].execute(
            f"ဒီ feedback အတိုင်း ဆောင်းပါးကို ပြင်ဆင်ပါ:\n{review}",
            context=article
        )

        # Step 5: အကျဉ်းချုပ်
        print("\n📝 Step 5: အကျဉ်းချုပ်...")
        summary = self.agents["summarizer"].execute(
            "ဒီဆောင်းပါးကို အကျဉ်းချုပ်ပါ",
            context=final_article
        )

        print("\n" + "=" * 50)
        return f"""## အကျဉ်းချုပ်
{summary}

## ဆောင်းပါး အပြည့်အစုံ
{final_article}

## Review Notes
{review}"""


# ===== Main =====

if __name__ == "__main__":
    print("=" * 50)
    print("🤝 Multi-Agent System")
    print("=" * 50)

    manager = ManagerAgent()

    topic = "AI Agent တွေက မြန်မာနိုင်ငံရဲ့ ပညာရေးကို ဘယ်လိုတိုးတက်စေနိုင်မလဲ"
    result = manager.run_pipeline(topic)
    print(result)
