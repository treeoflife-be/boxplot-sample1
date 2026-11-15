import plotly.graph_objects as go
import streamlit as st


st.set_page_config(page_title="상자그림 조절기", page_icon="📊", layout="wide")
st.title("상자그림")
st.caption("다섯 숫자 요약을 조절해 상자그림이 어떻게 바뀌는지 살펴보세요.")

defaults = {
    "editor_minimum": 0,
    "editor_q1": 25,
    "editor_median": 50,
    "editor_q3": 75,
    "editor_maximum": 100,
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

minimum = max(-100, min(100, int(st.session_state.editor_minimum)))
q1 = max(minimum, min(100, int(st.session_state.editor_q1)))
median = max(q1, min(100, int(st.session_state.editor_median)))
q3 = max(median, min(100, int(st.session_state.editor_q3)))
maximum = max(q3, min(100, int(st.session_state.editor_maximum)))
st.session_state.editor_minimum = minimum
st.session_state.editor_q1 = q1
st.session_state.editor_median = median
st.session_state.editor_q3 = q3
st.session_state.editor_maximum = maximum

st.subheader("다섯 숫자 요약")
st.caption("값은 -100부터 100까지 입력할 수 있으며, 최솟값 ≤ Q1 ≤ 중앙값 ≤ Q3 ≤ 최댓값 순서가 유지됩니다.")

inputs = st.columns(5)
with inputs[0]:
    minimum = st.number_input(
        "최솟값", min_value=-100, max_value=100, step=1, key="editor_minimum"
    )
with inputs[1]:
    q1 = st.number_input(
        "Q1 (제1사분위수)", min_value=minimum, max_value=100, step=1, key="editor_q1"
    )
with inputs[2]:
    median = st.number_input(
        "중앙값", min_value=q1, max_value=100, step=1, key="editor_median"
    )
with inputs[3]:
    q3 = st.number_input(
        "Q3 (제3사분위수)", min_value=median, max_value=100, step=1, key="editor_q3"
    )
with inputs[4]:
    maximum = st.number_input(
        "최댓값", min_value=q3, max_value=100, step=1, key="editor_maximum"
    )

figure = go.Figure(
    go.Box(
        y=[""],
        orientation="h",
        lowerfence=[minimum],
        q1=[q1],
        median=[median],
        q3=[q3],
        upperfence=[maximum],
        boxpoints=False,
        fillcolor="rgba(59, 130, 246, 0.25)",
        line={"color": "#2563eb", "width": 3},
        hovertemplate=(
            "최솟값: %{lowerfence}<br>"
            "Q1: %{q1}<br>"
            "중앙값: %{median}<br>"
            "Q3: %{q3}<br>"
            "최댓값: %{upperfence}<extra></extra>"
        ),
    )
)
padding = max((maximum - minimum) * 0.1, 1)
figure.update_layout(
    height=320,
    margin={"l": 40, "r": 30, "t": 20, "b": 30},
    showlegend=False,
    xaxis={
        "range": [minimum - padding, maximum + padding],
        "gridcolor": "#e2e8f0",
        "zeroline": False,
    },
    yaxis={"visible": False},
)
st.plotly_chart(figure, width="stretch", config={"displayModeBar": False})
