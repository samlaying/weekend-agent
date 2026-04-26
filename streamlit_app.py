import streamlit as st
from agent.core import WeekendAgent, MODEL_CONFIGS

st.set_page_config(page_title="周末活动规划助手", page_icon="🗓️", layout="wide")

st.title("🗓️ 周末活动规划助手")
st.caption("告诉我你的需求，我帮你把下午安排得明明白白")

# 侧边栏配置
with st.sidebar:
    model_name = st.selectbox("选择模型", options=list(MODEL_CONFIGS.keys()), index=0)
    st.markdown(f"当前模型: `{MODEL_CONFIGS[model_name]['model']}`")
    st.divider()
    st.markdown("### 快速模板")
    if st.button("朋友聚会"):
        st.session_state["preset"] = "和3个朋友下午出去玩，4个人2男2女，预算每人200，想玩桌游然后吃火锅"
    if st.button("亲子出游"):
        st.session_state["preset"] = "今天下午带5岁孩子和老婆出去玩，老婆在减肥想吃得健康点，预算300以内，别太远"

# 聊天区
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 用户输入
preset = st.session_state.pop("preset", None)
user_input = st.chat_input("描述你的周末计划...") or preset

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        # 实时展示 Agent 过程的容器
        status_area = st.empty()
        steps_area = st.empty()
        result_area = st.empty()

        steps_log = []

        def on_progress(event_type, data):
            if event_type == "thinking":
                status_area.info(f"🤔 {data}")
            elif event_type == "tool_call":
                name = data["name"]
                args_str = ", ".join(f"{k}={v}" for k, v in data["args"].items())
                steps_log.append(f"🔍 调用 **{name}**({args_str})")
                steps_area.markdown("\n".join(f"- {s}" for s in steps_log))
            elif event_type == "tool_result":
                steps_log.append(f"✅ 返回结果（已获取）")
                steps_area.markdown("\n".join(f"- {s}" for s in steps_log))

        agent = WeekendAgent(model_name=model_name)
        result = agent.run(user_input, on_progress=on_progress)

        status_area.empty()
        steps_area.empty()
        result_area.markdown(result)

    st.session_state.messages.append({"role": "assistant", "content": result})
