import json
from openai import OpenAI
from tools import TOOL_MAP
from tools.registry import TOOLS_SCHEMA
from .prompts import SYSTEM_PROMPT

class WeekendAgent:
    def __init__(self, api_key: str, base_url: str = "https://api.deepseek.com"):
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = "deepseek-v4-pro"
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    def _execute_tool(self, tool_name: str, arguments: dict) -> str:
        """执行工具调用，返回结果字符串"""
        func = TOOL_MAP.get(tool_name)
        if not func:
            return json.dumps({"error": f"未知工具: {tool_name}"}, ensure_ascii=False)

        result = func(**arguments)
        return json.dumps(result, ensure_ascii=False, indent=2)

    def run(self, user_input: str, on_progress=None) -> str:
        """
        Agent 主循环：
        用户输入 → LLM 思考 → 调用工具 → LLM 继续思考 → ... → 最终回复

        on_progress: 回调函数，接收 (event_type, data) 用于展示过程
            event_type: "thinking" | "tool_call" | "tool_result"
        """
        self.messages.append({"role": "user", "content": user_input})

        max_rounds = 10
        round_count = 0

        while round_count < max_rounds:
            round_count += 1

            if on_progress:
                on_progress("thinking", f"第 {round_count} 轮思考中...")

            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=self.messages,
                    tools=TOOLS_SCHEMA,
                    tool_choice="auto",
                    temperature=0.7
                )
            except Exception as e:
                return f"抱歉，系统暂时出了点问题：{e}。请稍后再试。"

            msg = response.choices[0].message
            self.messages.append(msg)

            if not msg.tool_calls:
                return msg.content

            for tool_call in msg.tool_calls:
                func_name = tool_call.function.name
                try:
                    func_args = json.loads(tool_call.function.arguments)
                    if on_progress:
                        on_progress("tool_call", {"name": func_name, "args": func_args})
                    result = self._execute_tool(func_name, func_args)
                except json.JSONDecodeError:
                    result = json.dumps({"error": "参数解析失败"}, ensure_ascii=False)
                except Exception as e:
                    result = json.dumps({"error": str(e)}, ensure_ascii=False)

                if on_progress:
                    on_progress("tool_result", result[:300])

                self.messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        return "规划轮次过多，已停止。请简化你的需求后重试。"
