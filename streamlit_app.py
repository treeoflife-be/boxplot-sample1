from statistics import median as calculate_median

import plotly.graph_objects as go
import streamlit as st


st.set_page_config(page_title="상자그림 조절기", page_icon="📊", layout="wide")
st.title("상자그림")
st.caption("다섯 숫자 요약을 조절해 상자그림이 어떻게 바뀌는지 살펴보세요.")

sample_data = [11.3, 11.2, 11.3, 11.0, 11.5, 11.4, 11.7, 12.0, 11.5, 12.1]
ordered_data = sorted(sample_data)
midpoint = len(ordered_data) // 2
adjustment_minimum = min(sample_data) - 5
adjustment_maximum = max(sample_data) + 5

defaults = {
    "editor_minimum": min(sample_data),
    "editor_q1": calculate_median(ordered_data[:midpoint]),
    "editor_median": calculate_median(ordered_data),
    "editor_q3": calculate_median(ordered_data[midpoint:]),
    "editor_maximum": max(sample_data),
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

minimum = max(
    adjustment_minimum,
    min(adjustment_maximum, float(st.session_state.editor_minimum)),
)
q1 = max(minimum, min(adjustment_maximum, float(st.session_state.editor_q1)))
median = max(q1, min(adjustment_maximum, float(st.session_state.editor_median)))
q3 = max(median, min(adjustment_maximum, float(st.session_state.editor_q3)))
maximum = max(q3, min(adjustment_maximum, float(st.session_state.editor_maximum)))
st.session_state.editor_minimum = minimum
st.session_state.editor_q1 = q1
st.session_state.editor_median = median
st.session_state.editor_q3 = q3
st.session_state.editor_maximum = maximum

st.subheader("다섯 숫자 요약")
st.caption(
    f"값은 {adjustment_minimum:.1f}부터 {adjustment_maximum:.1f}까지 조절할 수 있으며, "
    "최솟값 ≤ Q1 ≤ 중앙값 ≤ Q3 ≤ 최댓값 순서가 유지됩니다."
)

inputs = st.columns(5)
with inputs[0]:
    minimum = st.number_input(
        "최솟값",
        min_value=adjustment_minimum,
        max_value=adjustment_maximum,
        step=0.05,
        format="%.2f",
        key="editor_minimum",
    )
with inputs[1]:
    q1 = st.number_input(
        "Q1 (제1사분위수)",
        min_value=minimum,
        max_value=adjustment_maximum,
        step=0.05,
        format="%.2f",
        key="editor_q1",
    )
with inputs[2]:
    median = st.number_input(
        "중앙값",
        min_value=q1,
        max_value=adjustment_maximum,
        step=0.05,
        format="%.2f",
        key="editor_median",
    )
with inputs[3]:
    q3 = st.number_input(
        "Q3 (제3사분위수)",
        min_value=median,
        max_value=adjustment_maximum,
        step=0.05,
        format="%.2f",
        key="editor_q3",
    )
with inputs[4]:
    maximum = st.number_input(
        "최댓값",
        min_value=q3,
        max_value=adjustment_maximum,
        step=0.05,
        format="%.2f",
        key="editor_maximum",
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
