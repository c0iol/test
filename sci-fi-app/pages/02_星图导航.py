import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import time
from datetime import datetime
import random

from utils.data_generator import DataGenerator
from utils.styles import get_css, glitch_text, status_badge, sci_fi_panel

st.set_page_config(page_title="星图导航", page_icon="🌌", layout="wide")
st.markdown(get_css(), unsafe_allow_html=True)

if "dg" not in st.session_state:
    st.session_state.dg = DataGenerator(seed=42)

dg = st.session_state.dg

st.markdown(glitch_text("🌌 星际导航 • 深空星图", "h1"), unsafe_allow_html=True)

st.markdown("""
<div style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.8em; margin-bottom:20px;">
    当前坐标: (245.7, -132.4, 89.1) • 星历: 2187.3 • 已探索星系: 42
</div>
""", unsafe_allow_html=True)

star_df = dg.get_star_map_data()
route_df = dg.get_route_data()

known_stars = star_df[star_df["已知"]]
unknown_stars = star_df[~star_df["已知"]]

with st.sidebar:
    st.markdown(glitch_text("⚙️ 导航参数", "h3"), unsafe_allow_html=True)
    st.markdown("---")

    show_known = st.checkbox("显示已知星系", value=True)
    show_unknown = st.checkbox("显示未知天体", value=False)
    show_route = st.checkbox("显示航线", value=True)
    show_anomalies = st.checkbox("显示异常区域", value=True)

    st.markdown("---")
    st.markdown("### 星系过滤")

    min_resources, max_resources = st.slider(
        "资源丰富度", 0.0, 100.0, (0.0, 100.0), key="resource_range"
    )
    min_habitability = st.slider("最低宜居度", 0.0, 100.0, 0.0, key="habit_slider")

    st.markdown("---")
    st.markdown("### 视图控制")
    view_angle = st.select_slider(
        "视角", options=["俯视", "侧视", "正视", "自由"], value="自由"
    )

    chart_height = st.slider("图表高度", 400, 900, 650)

filtered_known = known_stars[
    (known_stars["资源丰富度"] >= min_resources) &
    (known_stars["资源丰富度"] <= max_resources) &
    (known_stars["宜居度"] >= min_habitability)
]
filtered_unknown = unknown_stars[
    (unknown_stars["资源丰富度"] >= min_resources) &
    (unknown_stars["资源丰富度"] <= max_resources)
]

fig = go.Figure()

asterism_color = "rgba(0, 240, 255, 0.08)"
for i in range(0, len(filtered_known) - 1, 3):
    group = filtered_known.iloc[i : min(i + 3, len(filtered_known))]
    if len(group) >= 2:
        fig.add_trace(go.Scatter3d(
            x=group["x"], y=group["y"], z=group["z"],
            mode="lines",
            line=dict(color=asterism_color, width=1),
            showlegend=False,
            hoverinfo="none",
        ))

if show_known and len(filtered_known) > 0:
    fig.add_trace(go.Scatter3d(
        x=filtered_known["x"], y=filtered_known["y"], z=filtered_known["z"],
        mode="markers+text",
        text=filtered_known["名称"],
        textposition="top center",
        textfont=dict(size=9, color="#8888aa", family="Roboto Mono"),
        marker=dict(
            size=filtered_known["资源丰富度"] / 8 + 3,
            color=filtered_known["宜居度"],
            colorscale=[
                [0, "#ff0044"],
                [0.25, "#ff6600"],
                [0.5, "#ffcc00"],
                [0.75, "#00ff88"],
                [1, "#00f0ff"],
            ],
            showscale=True,
            colorbar=dict(
                title="宜居度",
                titlefont=dict(color="#c0c0e0", size=10),
                tickfont=dict(color="#8888aa", size=9),
                thickness=15,
                len=0.5,
            ),
            line=dict(width=1, color="rgba(255,255,255,0.2)"),
            opacity=0.9,
        ),
        hovertemplate=(
            "<b>%{text}</b><br>" +
            "坐标: (%{x:.1f}, %{y:.1f}, %{z:.1f})<br>" +
            "宜居度: %{marker.color:.1f}%<br>" +
            "资源: %{customdata[0]:.1f}%<br>" +
            "距离: %{customdata[1]:.1f} 光年<br>" +
            "<extra></extra>"
        ),
        customdata=np.column_stack([
            filtered_known["资源丰富度"],
            filtered_known["距离_光年"],
        ]),
        name="已知星系",
        legendgroup="known",
    ))

if show_unknown and len(filtered_unknown) > 0:
    fig.add_trace(go.Scatter3d(
        x=filtered_unknown["x"], y=filtered_unknown["y"], z=filtered_unknown["z"],
        mode="markers",
        marker=dict(
            size=3,
            color="rgba(255, 255, 255, 0.3)",
            symbol="x",
            line=dict(width=0),
        ),
        hovertemplate="<b>%{text}</b><br>坐标: (%{x:.1f}, %{y:.1f}, %{z:.1f})<extra></extra>",
        text=filtered_unknown["名称"],
        name="未知天体",
        legendgroup="unknown",
    ))

if show_route and len(route_df) > 0:
    route_nodes = route_df[route_df["类型"] == "跃迁节点"]
    route_path = route_df[route_df["类型"] == "航道点"]

    fig.add_trace(go.Scatter3d(
        x=route_df["x"], y=route_df["y"], z=route_df["z"],
        mode="lines",
        line=dict(
            color="rgba(255, 0, 170, 0.3)",
            width=2,
            dash="dash",
        ),
        name="规划航线",
        showlegend=True,
        hoverinfo="none",
    ))

    if len(route_nodes) > 0:
        fig.add_trace(go.Scatter3d(
            x=route_nodes["x"], y=route_nodes["y"], z=route_nodes["z"],
            mode="markers",
            marker=dict(
                size=8,
                color="#ff00aa",
                symbol="diamond",
                line=dict(width=1, color="rgba(255,255,255,0.3)"),
            ),
            hovertemplate="<b>跃迁节点 %{customdata}</b><br>坐标: (%{x:.1f}, %{y:.1f}, %{z:.1f})<extra></extra>",
            customdata=route_nodes["序号"],
            name="跃迁节点",
            legendgroup="route",
        ))

if show_anomalies:
    anomaly_positions = [
        {"x": -120, "y": 80, "z": -30, "type": "暗物质团"},
        {"x": 200, "y": -150, "z": 60, "type": "时空裂隙"},
        {"x": -50, "y": -200, "z": -80, "type": "量子漩涡"},
        {"x": 300, "y": 100, "z": 40, "type": "中子星残骸"},
        {"x": -250, "y": -50, "z": 90, "type": "虫洞不稳定区"},
    ]

    for ano in anomaly_positions:
        u = np.linspace(0, 2 * np.pi, 20)
        v = np.linspace(0, np.pi, 20)
        r = 20
        x = ano["x"] + r * np.outer(np.cos(u), np.sin(v)).flatten()
        y = ano["y"] + r * np.outer(np.sin(u), np.sin(v)).flatten()
        z = ano["z"] + r * np.outer(np.ones(np.size(u)), np.cos(v)).flatten()

        fig.add_trace(go.Scatter3d(
            x=x, y=y, z=z,
            mode="markers",
            marker=dict(size=1.5, color="rgba(255, 0, 68, 0.3)"),
            showlegend=False,
            hoverinfo="none",
        ))

        fig.add_trace(go.Scatter3d(
            x=[ano["x"]], y=[ano["y"]], z=[ano["z"]],
            mode="markers+text",
            marker=dict(size=12, color="#ff0044", symbol="x", line=dict(width=2, color="#ff004480")),
            text=[f"⚠ {ano['type']}"],
            textposition="top center",
            textfont=dict(size=10, color="#ff0044", family="Orbitron"),
            hovertemplate=f"<b>{ano['type']}</b><br>坐标: ({ano['x']}, {ano['y']}, {ano['z']})<extra></extra>",
            name="异常区域",
            legendgroup="anomalies",
        ))

ship_x, ship_y, ship_z = 245.7, -132.4, 89.1
fig.add_trace(go.Scatter3d(
    x=[ship_x], y=[ship_y], z=[ship_z],
    mode="markers+text",
    marker=dict(
        size=14, color="#00f0ff",
        symbol="diamond",
        line=dict(width=3, color="#00f0ff80"),
    ),
    text=["<b>✦ 深红之星</b>"],
    textposition="top center",
    textfont=dict(size=12, color="#00f0ff", family="Orbitron"),
    hovertemplate="<b>深红之星号</b><br>当前位置: (%{x:.1f}, %{y:.1f}, %{z:.1f})<extra></extra>",
    name="本舰位置",
    legendgroup="ship",
))

eye_x, eye_y, eye_z = 1.5, 1.5, 1.0
if view_angle == "俯视":
    eye_x, eye_y, eye_z = 0, 0, 2.5
elif view_angle == "侧视":
    eye_x, eye_y, eye_z = 2.5, 0, 0.5
elif view_angle == "正视":
    eye_x, eye_y, eye_z = 0, 2.5, 0.5

fig.update_layout(
    scene=dict(
        xaxis=dict(
            title="X (光年)", showgrid=True, gridcolor="rgba(0,240,255,0.05)",
            zerolinecolor="rgba(0,240,255,0.1)", tickfont=dict(color="#8888aa", size=9),
            backgroundcolor="rgba(0,0,0,0)",
        ),
        yaxis=dict(
            title="Y (光年)", showgrid=True, gridcolor="rgba(0,240,255,0.05)",
            zerolinecolor="rgba(0,240,255,0.1)", tickfont=dict(color="#8888aa", size=9),
            backgroundcolor="rgba(0,0,0,0)",
        ),
        zaxis=dict(
            title="Z (光年)", showgrid=True, gridcolor="rgba(0,240,255,0.05)",
            zerolinecolor="rgba(0,240,255,0.1)", tickfont=dict(color="#8888aa", size=9),
            backgroundcolor="rgba(0,0,0,0)",
        ),
        bgcolor="rgba(10,10,40,0.3)",
        camera=dict(
            eye=dict(x=eye_x, y=eye_y, z=eye_z),
            center=dict(x=0, y=0, z=0),
        ),
        aspectmode="manual",
        aspectratio=dict(x=1.2, y=1.2, z=0.8),
        dragmode="turntable",
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#c0c0e0"),
    margin=dict(l=0, r=0, t=0, b=0),
    height=chart_height,
    showlegend=True,
    legend=dict(
        font=dict(color="#c0c0e0", size=10),
        bgcolor="rgba(10,10,40,0.6)",
        x=0.02, y=0.98,
        xanchor="left", yanchor="top",
        bordercolor="rgba(0,240,255,0.2)",
        borderwidth=1,
    ),
    hoverlabel=dict(
        bgcolor="#0a0a2e",
        font=dict(color="#c0c0e0", family="Roboto Mono"),
        bordercolor="rgba(0,240,255,0.3)",
    ),
)

st.plotly_chart(fig, use_container_width=True, key=f"starmap_{time.time()}")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📍 附近星系")
    nearby = filtered_known.nsmallest(5, "距离_光年")[["名称", "类型", "宜居度", "资源丰富度", "距离_光年"]]
    for _, row in nearby.iterrows():
        st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:space-between; 
                    padding:6px 12px; margin:3px 0; background:rgba(10,10,40,0.4); border-radius:4px;">
            <span style="font-family:'Orbitron',sans-serif; color:#c0c0e0; font-size:0.8em;">
                {row['名称']}
            </span>
            <span style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.75em;">
                {row['距离_光年']:.1f} 光年
            </span>
        </div>
        """, unsafe_allow_html=True)

with col2:
    st.markdown("### 🧭 导航信息")
    st.markdown(sci_fi_panel(f"""
        船位: ({ship_x}, {ship_y}, {ship_z})<br>
        目标星系: 无<br>
        航线状态: 待命<br>
        导航计算机: 在线<br>
        陀螺仪: 校准完成<br>
        星图版本: 2187.3.42
    """, title="导航数据", border_color="#00f0ff"), unsafe_allow_html=True)

st.caption(f"星图数据更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | 显示天体: {len(filtered_known) + len(filtered_unknown)}")
