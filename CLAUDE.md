# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Weekend Agent — 周末活动规划助手，基于 DeepSeek v4-pro + OpenAI SDK 手写编排的 AI Agent。用户描述需求（人数、预算、偏好），Agent 自主调用工具搜索活动和餐厅，生成带时间线的完整方案。

设计原则：不使用 LangChain 等重框架，手写 Agent 主循环，代码透明可讲解。

## Commands

```bash
# 安装依赖（使用 uv）
uv venv && uv pip install -r requirements.txt

# 命令行模式
.venv/Scripts/python main.py

# Web UI 模式
.venv/Scripts/streamlit run streamlit_app.py
```

## Architecture

**数据流：** 用户输入 → `WeekendAgent.run()` → LLM 思考 → 调用工具 → 工具结果喂回 LLM → 循环直到无 tool_calls → 输出最终方案

### Agent 核心循环 (`agent/core.py`)

`WeekendAgent` 维护 `self.messages` 对话历史，循环调用 LLM：
- LLM 返回 `tool_calls` → 执行工具，结果追加为 `role: "tool"` 消息，继续循环
- LLM 无 `tool_calls` → 返回最终文本方案
- 最多 10 轮防止死循环
- `on_progress` 回调支持实时展示过程（事件类型：thinking / tool_call / tool_result）

### 工具系统

- `tools/registry.py` — OpenAI function calling schema 定义（5 个工具）
- `tools/__init__.py` — `TOOL_MAP` 字典映射工具名到函数
- `tools/restaurant.py` — 餐厅搜索 / 空位查询 / 预订
- `tools/activity.py` — 活动搜索 / 预订
- Mock 数据在 `mock_data/` 下，工具函数按条件过滤 JSON 返回结果

### 两个入口

- `main.py` — CLI 交互，默认新建 Agent 实例
- `streamlit_app.py` — Web UI，聊天界面 + 侧边栏快速模板，通过 `on_progress` 实时展示工具调用过程

## Model Config

`agent/core.py` 中的 `MODEL_CONFIGS` 字典管理多模型，通过 `WeekendAgent(model_name=)` 切换：

| 名称 | 模型 ID | 平台 |
|---|---|---|
| `deepseek` | deepseek-v4-pro | api.deepseek.com |
| `qwen` | Qwen/Qwen3-30B-A3B-Thinking-2507 | api.siliconflow.cn |

新增模型只需在 `MODEL_CONFIGS` 中加一条配置即可。
