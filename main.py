import os
from agent.core import WeekendAgent

API_KEY = os.environ.get("DEEPSEEK_API_KEY", "sk-935f9203981c4ccea0cdb58c4f0b5d86")

def main():
    agent = WeekendAgent(api_key=API_KEY)

    print("=" * 50)
    print("  周末活动规划助手")
    print("  输入你的需求，我来帮你安排！")
    print("  输入 quit 退出")
    print("=" * 50)

    while True:
        user_input = input("\n你说: ").strip()
        if user_input.lower() in ("quit", "exit", "q"):
            break
        if not user_input:
            continue

        print("\n正在规划中...\n")
        result = agent.run(user_input)
        print("\n规划方案：")
        print(result)

if __name__ == "__main__":
    main()
