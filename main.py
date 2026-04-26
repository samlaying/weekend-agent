from agent.core import WeekendAgent, MODEL_CONFIGS

def main():
    print("=" * 50)
    print("  周末活动规划助手")
    print("  可用模型:", ", ".join(MODEL_CONFIGS.keys()))
    print("  输入 quit 退出")
    print("=" * 50)

    model_name = input("\n选择模型 (直接回车默认 deepseek): ").strip().lower()
    if not model_name:
        model_name = "deepseek"

    agent = WeekendAgent(model_name=model_name)

    print(f"\n已切换到模型: {agent.model}\n")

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
