import streamlit as st
import time
import random
from datetime import datetime

from utils.data_generator import DataGenerator, SHIP_SYSTEMS
from utils.styles import get_css, glitch_text, status_badge, scanline_animation, particle_stars

st.set_page_config(
    page_title="星际舰队指挥中心",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(get_css(), unsafe_allow_html=True)
st.markdown(scanline_animation(), unsafe_allow_html=True)
st.markdown(particle_stars(), unsafe_allow_html=True)

if "dg" not in st.session_state:
    st.session_state.dg = DataGenerator(seed=42)
if "auto_refresh" not in st.session_state:
    st.session_state.auto_refresh = True
if "refresh_count" not in st.session_state:
    st.session_state.refresh_count = 0
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "command_sound" not in st.session_state:
    st.session_state.command_sound = True

dg = st.session_state.dg

with st.sidebar:
    st.markdown(glitch_text("✦ 舰队指挥 ✦", "h3"), unsafe_allow_html=True)
    st.markdown("---")

    st.markdown("""
    <div style="text-align:center; font-family:'Orbitron',sans-serif; font-size:0.7em; color:#8888aa; letter-spacing:1px;">
        NCC-2187 • 深红之星
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 导航")

    st.page_link("app.py", label="🏛️  舰队总览", use_container_width=True)
    st.page_link("pages/01_飞船状态.py", label="🛸  飞船状态", use_container_width=True)
    st.page_link("pages/02_星图导航.py", label="🌌  星图导航", use_container_width=True)
    st.page_link("pages/03_船员管理.py", label="👨‍🚀  船员管理", use_container_width=True)

    st.markdown("---")

    st.markdown("### 系统控制")
    st.session_state.auto_refresh = st.toggle("自动刷新", value=st.session_state.auto_refresh)
    st.session_state.command_sound = st.toggle("音效反馈", value=st.session_state.command_sound)

    refresh_rate = st.slider("刷新间隔(秒)", 1, 10, 3)

    st.markdown("### 时间")
    st.markdown(f"""
    <div style="font-family:'Roboto Mono',monospace; color:#00f0ff; font-size:0.85em; text-align:center;">
        {datetime.now().strftime('%Y-%m-%d<br>%H:%M:%S')}
    </div>
    """, unsafe_allow_html=True)

    telemetry = dg.get_telemetry()
    alert = telemetry.alert_level
    st.markdown(f"""
    <div style="text-align:center; margin-top:10px;">
        <span style="font-family:'Orbitron',sans-serif; font-size:0.7em; color:#8888aa;">警戒级别</span><br>
        <span style="font-family:'Orbitron',sans-serif; font-size:1.4em; 
              color:{'#00ff88' if alert=='绿色' else '#ffcc00' if alert=='黄色' else '#ff0044'};
              text-shadow: 0 0 20px {'#00ff8840' if alert=='绿色' else '#ffcc0040' if alert=='黄色' else '#ff004440'};
              letter-spacing:4px;">
            {alert}
        </span>
    </div>
    """, unsafe_allow_html=True)

    if telemetry.alert_level != "绿色":
        anomaly = dg.get_anomaly_info()
        if anomaly["active"]:
            st.error(f"🚨 异常事件: {anomaly['type']}")

st.markdown(glitch_text("✦ 星际舰队指挥中心 ✦ 深红之星号", "h1"), unsafe_allow_html=True)

st.markdown("""
<div style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.8em; text-align:center; margin-bottom:20px;">
    Stellar Fleet Command Center • UFS Crimson Star • NCC-2187
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("曲速引擎温度", f"{telemetry.warp_core_temp:.1f}°C", f"{random.uniform(-2,2):+.1f}°C")
with col2:
    st.metric("护盾强度", f"{telemetry.shield_strength:.1f}%", f"{random.uniform(-5,1):+.1f}%")
with col3:
    st.metric("船体完整性", f"{telemetry.hull_integrity:.2f}%", f"{random.uniform(-0.5,0.1):+.2f}%")
with col4:
    status_label = {"绿色": "🟢 正常", "黄色": "🟡 注意", "红色": "🔴 危险"}[telemetry.alert_level]
    st.metric("状态", status_label, telemetry.alert_level)

st.markdown("---")

tab_overview, tab_systems, tab_missions = st.tabs(["📊 舰队概览", "⚙️ 系统状态", "📋 任务日志"])

with tab_overview:
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### ⚡ 能源分布")
        energy_data = {
            "曲速引擎": random.uniform(20, 40),
            "护盾系统": random.uniform(15, 30),
            "生命维持": random.uniform(5, 15),
            "武器系统": random.uniform(5, 20),
            "传感器": random.uniform(3, 10),
            "其他": random.uniform(5, 15),
        }
        total = sum(energy_data.values())
        for sys, val in energy_data.items():
            pct = val / total * 100
            bar_color = "#00f0ff" if sys != "武器系统" else "#ff00aa"
            st.markdown(f"""
            <div style="margin:8px 0; font-family:'Roboto Mono',monospace;">
                <div style="display:flex; justify-content:space-between; color:#c0c0e0; font-size:0.8em;">
                    <span>{sys}</span>
                    <span>{pct:.1f}%</span>
                </div>
                <div style="background:rgba(255,255,255,0.05); border-radius:4px; height:8px; overflow:hidden;">
                    <div style="width:{pct}%; height:100%; background:{bar_color}; 
                         border-radius:4px; box-shadow:0 0 8px {bar_color}60;
                         transition: width 0.5s ease;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📡 传感器读数")
        sensors = {
            "辐射水平": telemetry.radiation_level,
            "曲速因子": telemetry.speed_warp_factor,
            "氧气含量": telemetry.life_support_o2,
            "能量储备": telemetry.energy_reserve,
            "核心输出": telemetry.power_output,
        }
        for name, val in sensors.items():
            pct = min(100, val / (100 if name != "辐射水平" else 5) * 100)
            bar_color = "#00ff88" if pct > 50 else "#ffcc00" if pct > 25 else "#ff0044"
            st.markdown(f"""
            <div style="margin:6px 0; font-family:'Roboto Mono',monospace; font-size:0.85em;">
                <div style="display:flex; justify-content:space-between; color:#c0c0e0;">
                    <span>{name}</span>
                    <span>{val:.2f}</span>
                </div>
                <div style="background:rgba(255,255,255,0.05); border-radius:4px; height:6px; overflow:hidden;">
                    <div style="width:{pct}%; height:100%; background:{bar_color}; 
                         border-radius:4px; box-shadow:0 0 6px {bar_color}60;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

with tab_systems:
    sys_df = dg.get_ship_status_df()
    for _, row in sys_df.iterrows():
        sys_status_html = status_badge(row["状态"])
        health_val = row["健康度"]
        health_color = "#00ff88" if health_val > 70 else "#ffcc00" if health_val > 40 else "#ff0044"
        st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:space-between; 
                    padding:8px 16px; margin:4px 0; 
                    background:rgba(10,10,40,0.6); border-radius:6px;
                    border-left: 3px solid {health_color};">
            <span style="font-family:'Orbitron',sans-serif; color:#c0c0e0; font-size:0.8em;">
                {row["系统"]}
            </span>
            <div style="display:flex; align-items:center; gap:20px;">
                <div style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.8em;">
                    {health_val:.1f}%
                </div>
                <div style="width:100px; height:4px; background:rgba(255,255,255,0.05); border-radius:2px;">
                    <div style="width:{health_val}%; height:100%; background:{health_color};
                         border-radius:2px; transition: width 0.5s;"></div>
                </div>
                {sys_status_html}
            </div>
        </div>
        """, unsafe_allow_html=True)

with tab_missions:
    mission_df = dg.get_mission_log(15)
    for _, row in mission_df.iterrows():
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:12px; padding:6px 12px; margin:3px 0;
                    background:rgba(10,10,40,0.4); border-radius:4px; font-size:0.8em;">
            <span style="font-family:'Roboto Mono',monospace; color:#00f0ff;">{row['任务编号']}</span>
            <span style="color:#8888aa;">|</span>
            <span style="font-family:'Roboto Mono',monospace; color:#c0c0e0;">{row['日期']}</span>
            <span style="color:#8888aa;">|</span>
            <span style="font-family:'Orbitron',sans-serif; color:#ff00aa; font-size:0.75em;">{row['类型']}</span>
            <span style="color:#8888aa;">|</span>
            <span style="font-family:'Roboto Mono',monospace; color:#c0c0e0;">{row['目的地']}</span>
            <span style="margin-left:auto;">{status_badge(row['状态'])}</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.caption(f"最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | 数据循环 #{st.session_state.refresh_count}")

if st.session_state.auto_refresh:
    st.session_state.refresh_count += 1
    time.sleep(refresh_rate)
    st.rerun()
