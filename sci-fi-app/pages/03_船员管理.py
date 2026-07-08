import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import time
from datetime import datetime
import random

from utils.data_generator import DataGenerator, CREW_NAMES, CREW_ROLES, SPECIAL_SKILLS
from utils.styles import get_css, glitch_text, status_badge, sci_fi_panel

st.set_page_config(page_title="船员管理", page_icon="👨‍🚀", layout="wide")
st.markdown(get_css(), unsafe_allow_html=True)

if "dg" not in st.session_state:
    st.session_state.dg = DataGenerator(seed=42)

dg = st.session_state.dg
crew_data = dg.get_crew_data()

st.markdown(glitch_text("👨‍🚀 船员管理 • 人员状态", "h1"), unsafe_allow_html=True)

st.markdown("""
<div style="font-family:'Roboto Mono',monospace; color:#8888aa; font-size:0.8em; margin-bottom:20px;">
    总人数: {} • 在岗: {} • 执勤中: {} • 健康率: {:.1f}%
</div>
""".format(
    len(crew_data),
    sum(1 for c in crew_data if c["状态"] in ["在岗", "任务中"]),
    sum(1 for c in crew_data if c["状态"] == "任务中"),
    random.uniform(94, 99),
), unsafe_allow_html=True)

tab_roster, tab_skills, tab_schedule = st.tabs(["📋 人员名册", "🎯 技能矩阵", "📅 值班安排"])

with tab_roster:
    col1, col2 = st.columns([1, 3])

    with col1:
        st.markdown("### 🔍 筛选")
        search_name = st.text_input("搜索姓名", placeholder="输入姓名...")
        role_filter = st.multiselect("职位筛选", options=CREW_ROLES)
        status_filter = st.multiselect(
            "状态筛选", options=["在岗", "休息", "轮休", "任务中", "离职"]
        )
        min_exp = st.selectbox("最低经验等级", options=["全部", "初级", "中级", "高级", "精英", "传奇"])

    with col2:
        filtered_crew = crew_data
        if search_name:
            filtered_crew = [c for c in filtered_crew if search_name.lower() in c["姓名"].lower()]
        if role_filter:
            filtered_crew = [c for c in filtered_crew if c["职位"] in role_filter]
        if status_filter:
            filtered_crew = [c for c in filtered_crew if c["状态"] in status_filter]
        if min_exp != "全部":
            levels = ["初级", "中级", "高级", "精英", "传奇"]
            min_idx = levels.index(min_exp)
            filtered_crew = [c for c in filtered_crew if c["经验等级"] in levels[levels.index(min_exp):]]

        crew_df = pd.DataFrame(filtered_crew)
        display_cols = ["姓名", "职位", "年龄", "服役年限", "状态", "经验等级", "任务次数", "忠诚度", "心理评估"]
        st.dataframe(crew_df[display_cols], use_container_width=True, hide_index=True)

        st.markdown("---")

        if filtered_crew:
            selected_name = st.selectbox("选择船员查看详情", options=[c["姓名"] for c in filtered_crew])
            selected = next(c for c in filtered_crew if c["姓名"] == selected_name)

            c1, c2, c3 = st.columns(3)

            with c1:
                st.markdown(sci_fi_panel(f"""
                    <b style="color:#00f0ff;">{selected['姓名']}</b><br>
                    职位: {selected['职位']}<br>
                    经验等级: {selected['经验等级']}<br>
                    状态: {selected['状态']}
                """, title="基本信息"), unsafe_allow_html=True)

            with c2:
                st.markdown(sci_fi_panel(f"""
                    年龄: {selected['年龄']}<br>
                    服役年限: {selected['服役年限']} 年<br>
                    任务次数: {selected['任务次数']}<br>
                    忠诚度: {selected['忠诚度']}%
                """, title="履历数据"), unsafe_allow_html=True)

            with c3:
                st.markdown(sci_fi_panel(f"""
                    心理评估: {selected['心理评估']}<br>
                    当前状态: {status_badge(selected['状态'])}<br><br>
                    <span style="color:#8888aa; font-size:0.8em;">
                    "勇气不是没有恐惧，而是战胜恐惧"<br>
                    — 星联格言
                    </span>
                """, title="评估"), unsafe_allow_html=True)

with tab_skills:
    st.markdown("### 🎯 技能分布热力图")

    selected_role = st.selectbox("按职位筛选", options=["全部"] + CREW_ROLES)

    skill_data = []
    for c in crew_data:
        if selected_role != "全部" and c["职位"] != selected_role:
            continue
        for skill, score in c["技能评分"].items():
            skill_data.append({"姓名": c["姓名"], "技能": skill, "评分": score})

    if skill_data:
        skill_df = pd.DataFrame(skill_data)

        pivot = skill_df.pivot_table(index="姓名", columns="技能", values="评分", aggfunc="mean").fillna(0)

        fig = go.Figure(data=go.Heatmap(
            z=pivot.values,
            x=list(pivot.columns),
            y=list(pivot.index),
            colorscale=[
                [0, "rgba(10,10,40,0.8)"],
                [0.25, "#ff0044"],
                [0.5, "#ffcc00"],
                [0.75, "#00ff88"],
                [1, "#00f0ff"],
            ],
            hovertemplate="<b>%{y}</b><br>技能: %{x}<br>评分: %{z:.1f}<extra></extra>",
            texttemplate="%{z:.0f}",
            textfont=dict(size=8, color="white"),
            zmin=0, zmax=100,
        ))

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(10,10,40,0.3)",
            plot_bgcolor="rgba(10,10,40,0.3)",
            font=dict(color="#c0c0e0", family="Roboto Mono", size=10),
            margin=dict(l=80, r=20, t=20, b=120),
            height=max(400, len(pivot) * 25 + 100),
            xaxis=dict(
                tickangle=-45,
                tickfont=dict(size=9),
                side="bottom",
            ),
            yaxis=dict(tickfont=dict(size=9)),
        )

        st.plotly_chart(fig, use_container_width=True, key=f"heatmap_{time.time()}")

        st.markdown("### 📊 技能统计")
        col1, col2 = st.columns(2)

        with col1:
            avg_skills = skill_df.groupby("技能")["评分"].mean().sort_values(ascending=True)
            fig = go.Figure(go.Bar(
                x=avg_skills.values,
                y=list(avg_skills.index),
                orientation="h",
                marker=dict(
                    color=avg_skills.values,
                    colorscale=[
                        [0, "#ff0044"],
                        [0.5, "#ffcc00"],
                        [1, "#00f0ff"],
                    ],
                    line=dict(width=1, color="rgba(255,255,255,0.1)"),
                ),
                hovertemplate="<b>%{y}</b><br>平均评分: %{x:.1f}<extra></extra>",
            ))
            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(10,10,40,0.3)",
                plot_bgcolor="rgba(10,10,40,0.3)",
                font=dict(color="#c0c0e0", family="Roboto Mono", size=10),
                xaxis=dict(title="平均评分", range=[0, 100]),
                yaxis=dict(tickfont=dict(size=9)),
                margin=dict(l=20, r=20, t=10, b=40),
                height=400,
            )
            st.plotly_chart(fig, use_container_width=True, key=f"avg_skills_{time.time()}")

        with col2:
            role_counts = pd.DataFrame(crew_data)["职位"].value_counts()
            fig = go.Figure(data=[go.Pie(
                labels=list(role_counts.index),
                values=list(role_counts.values),
                marker=dict(
                    colors=px.colors.sequential.Plasma_r,
                    line=dict(color="#0a0a1a", width=2),
                ),
                textfont=dict(color="#c0c0e0", family="Roboto Mono", size=10),
                hovertemplate="<b>%{label}</b><br>人数: %{value}<br>占比: %{percent}<extra></extra>",
            )])
            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(10,10,40,0.3)",
                plot_bgcolor="rgba(10,10,40,0.3)",
                font=dict(color="#c0c0e0"),
                margin=dict(l=10, r=10, t=10, b=10),
                height=400,
                showlegend=True,
                legend=dict(font=dict(size=9), bgcolor="rgba(10,10,40,0.5)"),
            )
            st.plotly_chart(fig, use_container_width=True, key=f"role_pie_{time.time()}")

with tab_schedule:
    st.markdown("### 📅 本周值班安排")

    schedule_df = dg.get_schedule_data(days=7)
    schedule_df["日期"] = pd.to_datetime(schedule_df["日期"])

    col1, col2 = st.columns([1, 3])

    with col1:
        sel_day = st.selectbox("选择日期", options=sorted(schedule_df["日期"].dt.date.unique()))
        sel_zone = st.multiselect(
            "值班区筛选",
            options=["舰桥", "引擎室", "实验室", "医疗舱", "武器控制", "导航室"]
        )

    with col2:
        day_schedule = schedule_df[schedule_df["日期"].dt.date == sel_day]
        if sel_zone:
            day_schedule = day_schedule[day_schedule["值班区"].isin(sel_zone)]

        if not day_schedule.empty:
            for zone in ["舰桥", "引擎室", "实验室", "医疗舱", "武器控制", "导航室"]:
                zone_schedule = day_schedule[day_schedule["值班区"] == zone]
                if len(zone_schedule) > 0 and (not sel_zone or zone in sel_zone):
                    crew_names = zone_schedule["姓名"].tolist()
                    st.markdown(f"""
                    <div style="display:flex; align-items:center; gap:16px; padding:8px 12px; margin:4px 0;
                                background:rgba(10,10,40,0.4); border-left:3px solid #00f0ff; border-radius:4px;">
                        <span style="font-family:'Orbitron',sans-serif; color:#00f0ff; font-size:0.75em; min-width:80px;">
                            {zone}
                        </span>
                        <span style="font-family:'Roboto Mono',monospace; color:#c0c0e0; font-size:0.8em;">
                            {' • '.join(crew_names)}
                        </span>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("该时段无值班安排")

    st.markdown("---")
    st.markdown("### 📊 值班统计")
    col1, col2, col3 = st.columns(3)

    with col1:
        total_shifts = len(schedule_df)
        st.metric("总班次", total_shifts, f"本周")

    with col2:
        unique_crew = schedule_df["姓名"].nunique()
        st.metric("值班人数", unique_crew, f"/ {len(CREW_NAMES)} 人")

    with col3:
        avg_shift = total_shifts / max(unique_crew, 1)
        st.metric("人均班次", f"{avg_shift:.1f}")

st.markdown("---")
st.caption(f"数据更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | 船员数据库 v2.1")
