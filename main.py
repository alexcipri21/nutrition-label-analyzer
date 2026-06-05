import os

from agents.vision import VisionAgent
from agents.nutrition import NutritionAgent
from agents.coach import CoachAgent

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise ValueError("HF_TOKEN environment variable is not set")

IMAGE_PATH = 'images/cornflakes.jpeg'

def run_mission():
    print("\n   🥪 AI Nutrition Analyzer")
    print("-" * 35)

    vision = VisionAgent(HF_TOKEN)
    nutrition_dict = vision.extract_nutrition_label(IMAGE_PATH)

    if "error" in nutrition_dict:
        print(f"❌ Vision error: {nutrition_dict['error']}")
        return

    raw_nutrition_text = nutrition_dict.get("raw_text", "")

    nutrition = NutritionAgent(HF_TOKEN)
    nutrition_info = nutrition.get_calories(raw_nutrition_text)

    coach = CoachAgent(HF_TOKEN)
    advice = coach.critique_meal(nutrition_info)

    print("\n📊 Macro Breakdown")
    print(f"\n{nutrition_info}")

    print("\n🪖 Coach Feedback")

    print(f"\n{advice}")
    print("\n" + "-" * 35)


if __name__ == "__main__":
    run_mission()