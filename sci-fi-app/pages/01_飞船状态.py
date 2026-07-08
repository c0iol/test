import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import time
from datetime import datetime
import random

from utils.data_generator import DataGenerator, SHIP_SYSTEMS
from utils.styles import get_css, glitch_text, status_badge, sci_fi_panel

st.set_page_config(page_title="飞船状态", page_icon="🛸", layout="wide")
st.markdown(get_css(), unsafe_allow_html=True)

if "dg" not in st.session_state:
    st.session_state.dg = DataGenerator(seed=42)

dg = st.session_state.dg
telemetry = dg.get_telemetry()

st.markdown(glitch_text("🛸 飞船状态监控 • 实时遥测", "h1"), unsafe_allow_html=True)

st.markdown("""
<div style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.8em; margin-bottom:20px;">
    系统时间: {} • 数据链路: 已连接 • 采样率: 2Hz
</div>
""".format(datetime.now().strftime('%H:%M:%S')), unsafe_allow_html=True)

g1, g2, g3 = st.columns([1, 1, 1])

with g1:
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=telemetry.shield_strength,
        title={"text": "护盾强度", "font": {"color": "#00f0ff", "family": "Orbitron"}},
        delta={"reference": 80, "increasing": {"color": "#00ff88"}, "decreasing": {"color": "#ff0044"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#00f0ff", "tickfont": {"color": "#8888aa"}},
            "bar": {"color": "#00f0ff", "thickness": 0.4},
            "bgcolor": "rgba(10,10,40,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 30], "color": "rgba(255,0,68,0.2)"},
                {"range": [30, 60], "color": "rgba(255,204,0,0.15)"},
                {"range": [60, 100], "color": "rgba(0,255,136,0.1)"},
            ],
            "threshold": {
                "line": {"color": "#ff0044", "width": 3},
                "thickness": 0.6,
                "value": 30,
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#00f0ff"}, height=250, margin=dict(l=30, r=30, t=50, b=30),
    )
    fig.update_layout(annotations=[go.layout.Annotation(
        x=0.5, y=0.3, xref="paper", yref="paper",
        text=f"⚡ {telemetry.shield_strength:.1f}%",
        font=dict(family="Roboto Mono", size=16, color="#00f0ff"),
        showarrow=False,
    )])
    st.plotly_chart(fig, use_container_width=True, key=f"gauge_shield_{time.time()}")

with g2:
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=telemetry.hull_integrity,
        title={"text": "船体完整性", "font": {"color": "#00ff88", "family": "Orbitron"}},
        delta={"reference": 95, "increasing": {"color": "#00ff88"}, "decreasing": {"color": "#ff0044"}},
        gauge={
            "axis": {"range": [0, 100], "tickcolor": "#00ff88", "tickfont": {"color": "#8888aa"}},
            "bar": {"color": "#00ff88"},
            "bgcolor": "rgba(10,10,40,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 40], "color": "rgba(255,0,68,0.2)"},
                {"range": [40, 75], "color": "rgba(255,204,0,0.15)"},
                {"range": [75, 100], "color": "rgba(0,255,136,0.1)"},
            ],
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#00ff88"}, height=250, margin=dict(l=30, r=30, t=50, b=30),
    )
    st.plotly_chart(fig, use_container_width=True, key=f"gauge_hull_{time.time()}")

with g3:
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=telemetry.warp_core_temp,
        title={"text": "曲速核心温度", "font": {"color": "#ff00aa", "family": "Orbitron"}},
        delta={"reference": 100, "increasing": {"color": "#ff0044"}, "decreasing": {"color": "#00ff88"}},
        gauge={
            "axis": {"range": [60, 150], "tickcolor": "#ff00aa", "tickfont": {"color": "#8888aa"}},
            "bar": {"color": "#ff00aa"},
            "bgcolor": "rgba(10,10,40,0)",
            "borderwidth": 0,
            "steps": [
                {"range": [60, 90], "color": "rgba(0,255,136,0.1)"},
                {"range": [90, 120], "color": "rgba(255,204,0,0.15)"},
                {"range": [120, 150], "color": "rgba(255,0,68,0.2)"},
            ],
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#ff00aa"}, height=250, margin=dict(l=30, r=30, t=50, b=30),
    )
    st.plotly_chart(fig, use_container_width=True, key=f"gauge_warp_{time.time()}")

st.markdown("---")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📈 遥测历史趋势")
    history = dg.get_history(minutes=5)

    fig = go.Figure()
    metrics = [
        ("power_output", "能量输出", "#00f0ff"),
        ("shield_strength", "护盾强度", "#00ff88"),
        ("warp_core_temp", "核心温度", "#ff00aa"),
        ("speed_warp_factor", "曲速因子", "#ffcc00"),
    ]
    for col_key, name, color in metrics:
        fig.add_trace(go.Scatter(
            x=history["timestamp"], y=history[col_key],
            mode="lines", name=name,
            line=dict(color=color, width=2),
            hovertemplate=f"<b>{name}</b><br>%{{y:.2f}}<br>%{{x|%H:%M:%S}}<extra></extra>"
        ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(10,10,40,0.3)",
        plot_bgcolor="rgba(10,10,40,0.3)",
        font=dict(color="#c0c0e0", family="Roboto Mono"),
        hovermode="x unified",
        legend=dict(
            font=dict(color="#c0c0e0", size=10),
            bgcolor="rgba(10,10,40,0.5)",
        ),
        margin=dict(l=40, r=20, t=20, b=40),
        height=400,
        xaxis=dict(
            title="时间", showgrid=True, gridcolor="rgba(0,240,255,0.05)",
            tickfont=dict(color="#8888aa", size=10),
            tickformat="%H:%M:%S",
        ),
        yaxis=dict(
            showgrid=True, gridcolor="rgba(0,240,255,0.05)",
            tickfont=dict(color="#8888aa", size=10),
        ),
    )
    st.plotly_chart(fig, use_container_width=True, key=f"history_{time.time()}")

with col2:
    st.markdown("### ⚡ 能量分配")
    labels = ["曲速引擎", "护盾", "生命维持", "武器", "传感器", "其他"]
    values = [35, 22, 12, 15, 8, 8]
    colors = ["#00f0ff", "#00ff88", "#ffcc00", "#ff00aa", "#8888ff", "#8888aa"]

    fig = go.Figure(data=[go.Pie(
        labels=labels, values=values,
        marker=dict(colors=colors, line=dict(color="#0a0a1a", width=2)),
        textfont=dict(color="#c0c0e0", family="Roboto Mono", size=11),
        hovertemplate="<b>%{label}</b><br>%{percent}<extra></extra>",
    )])
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(10,10,40,0.3)",
        plot_bgcolor="rgba(10,10,40,0.3)",
        font=dict(color="#c0c0e0"),
        margin=dict(l=10, r=10, t=10, b=10),
        height=300,
        showlegend=True,
        legend=dict(font=dict(size=10), bgcolor="rgba(10,10,40,0.5)"),
    )
    st.plotly_chart(fig, use_container_width=True, key=f"pie_energy_{time.time()}")

    st.markdown("### 🚨 活动告警")
    anomaly = dg.get_anomaly_info()
    if anomaly["active"]:
        st.error(f"⚠️ {anomaly['type']}")
    else:
        st.info("✅ 所有系统正常")

st.markdown("---")
c1, c2, c3, c4 = st.columns(4)

stat_metrics = [
    ("曲速因子", f"WF {telemetry.speed_warp_factor:.2f}", "#ffcc00"),
    ("氧气水平", f"{telemetry.life_support_o2:.1f}%", "#00ff88"),
    ("能量储备", f"{telemetry.energy_reserve:.1f}%", "#00f0ff"),
    ("辐射水平", f"{telemetry.radiation_level:.3f} µSv", "#ff00aa"),
]

for col, (label, value, color) in zip([c1, c2, c3, c4], stat_metrics):
    with col:
        st.markdown(f"""
        <div style="background:rgba(10,10,40,0.6); border:1px solid {color}30; border-radius:8px; 
                    padding:16px; text-align:center; box-shadow: 0 0 15px {color}10;">
            <div style="font-family:'Orbitron',sans-serif; color:{color}; font-size:0.7em; letter-spacing:2px;">
                {label}
            </div>
            <div style="font-family:'Roboto Mono',monospace; color:#c0c0e0; font-size:1.5em; margin-top:8px;
                        text-shadow: 0 0 10px {color}40;">
                {value}
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.caption(f"最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if st.button("🔄 手动刷新", use_container_width=True):
    st.rerun()

auto_refresh = st.session_state.get("auto_refresh", False)
if auto_refresh:
    time.sleep(st.session_state.get("refresh_rate", 3))
    st.rerun()
