def get_css():
    return """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Roboto+Mono:wght@300;400;700&display=swap');

        :root {
            --neon-cyan: #00f0ff;
            --neon-magenta: #ff00aa;
            --neon-green: #00ff88;
            --neon-yellow: #ffcc00;
            --neon-red: #ff0044;
            --bg-deep: #0a0a1a;
            --bg-panel: rgba(10, 10, 40, 0.85);
            --border-glow: 0 0 10px rgba(0, 240, 255, 0.3);
        }

        .stApp {
            background: linear-gradient(135deg, #0a0a1a 0%, #0d0d2b 50%, #0a0a1a 100%);
        }

        h1, h2, h3, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
            font-family: 'Orbitron', sans-serif !important;
            color: var(--neon-cyan) !important;
            text-shadow: 0 0 20px rgba(0, 240, 255, 0.5), 0 0 40px rgba(0, 240, 255, 0.2);
            letter-spacing: 2px;
        }

        .stSidebar {
            background: linear-gradient(180deg, #0a0a2e 0%, #0d0d3a 100%) !important;
            border-right: 1px solid rgba(0, 240, 255, 0.2);
        }

        .stSidebar .stMarkdown h3 {
            color: var(--neon-magenta) !important;
            text-shadow: 0 0 15px rgba(255, 0, 170, 0.4);
        }

        .stButton > button {
            font-family: 'Orbitron', sans-serif !important;
            background: transparent !important;
            border: 1px solid var(--neon-cyan) !important;
            color: var(--neon-cyan) !important;
            border-radius: 4px !important;
            text-transform: uppercase !important;
            letter-spacing: 2px !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.1);
        }

        .stButton > button:hover {
            background: rgba(0, 240, 255, 0.1) !important;
            box-shadow: 0 0 20px rgba(0, 240, 255, 0.4), inset 0 0 20px rgba(0, 240, 255, 0.1) !important;
            transform: translateY(-2px);
        }

        .stMetric {
            background: var(--bg-panel) !important;
            border: 1px solid rgba(0, 240, 255, 0.2) !important;
            border-radius: 8px !important;
            padding: 16px !important;
            box-shadow: var(--border-glow) !important;
        }

        .stMetric label {
            font-family: 'Orbitron', sans-serif !important;
            color: var(--neon-cyan) !important;
            font-size: 0.7em !important;
        }

        .stMetric [data-testid="stMetricValue"] {
            font-family: 'Roboto Mono', monospace !important;
            color: var(--neon-green) !important;
            text-shadow: 0 0 15px rgba(0, 255, 136, 0.3);
            font-size: 2em !important;
        }

        .stDataFrame {
            background: var(--bg-panel) !important;
            border: 1px solid rgba(0, 240, 255, 0.15) !important;
            border-radius: 8px !important;
        }

        .stDataFrame th {
            font-family: 'Orbitron', sans-serif !important;
            color: var(--neon-cyan) !important;
            background: rgba(0, 240, 255, 0.05) !important;
        }

        .stDataFrame td {
            font-family: 'Roboto Mono', monospace !important;
            color: #c0c0e0 !important;
        }

        .stExpander {
            background: var(--bg-panel) !important;
            border: 1px solid rgba(0, 240, 255, 0.15) !important;
            border-radius: 8px !important;
            box-shadow: var(--border-glow) !important;
        }

        .stExpander summary {
            font-family: 'Orbitron', sans-serif !important;
            color: var(--neon-cyan) !important;
        }

        .element-container:has(> .status-panel) {
            background: var(--bg-panel);
            border: 1px solid rgba(0, 240, 255, 0.2);
            border-radius: 8px;
            padding: 10px 16px;
            margin: 8px 0;
            box-shadow: 0 0 15px rgba(0, 240, 255, 0.1);
        }

        .stSelectbox label, .stSlider label, .stRadio label {
            font-family: 'Orbitron', sans-serif !important;
            color: var(--neon-cyan) !important;
        }

        .stSelectbox > div > div {
            background: rgba(10, 10, 40, 0.9) !important;
            border: 1px solid rgba(0, 240, 255, 0.3) !important;
            color: var(--neon-cyan) !important;
            font-family: 'Roboto Mono', monospace !important;
        }

        .stProgress > div > div {
            background: linear-gradient(90deg, var(--neon-cyan), var(--neon-magenta)) !important;
        }

        .streamlit-expanderHeader {
            font-family: 'Orbitron', sans-serif !important;
        }

        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #0a0a1a;
        }
        ::-webkit-scrollbar-thumb {
            background: linear-gradient(180deg, var(--neon-cyan), var(--neon-magenta));
            border-radius: 4px;
        }

        hr {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, var(--neon-cyan), transparent);
            margin: 20px 0;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 2px;
            background: rgba(10, 10, 40, 0.5);
            border-radius: 8px;
            padding: 4px;
        }

        .stTabs [data-baseweb="tab"] {
            font-family: 'Orbitron', sans-serif !important;
            color: #8888aa !important;
            border-radius: 4px !important;
        }

        .stTabs [aria-selected="true"] {
            color: var(--neon-cyan) !important;
            background: rgba(0, 240, 255, 0.1) !important;
            box-shadow: 0 0 10px rgba(0, 240, 255, 0.2);
        }
    </style>
    """

def glitch_text(text, tag="h2"):
    return f"""
    <{tag} style="
        font-family: 'Orbitron', sans-serif;
        color: #00f0ff;
        text-shadow: 2px 2px 0px rgba(255,0,170,0.3), -2px -2px 0px rgba(0,240,255,0.3);
        animation: glitch 3s infinite;
        position: relative;
    ">
        {text}
    </{tag}>
    <style>
        @keyframes glitch {{
            0%, 100% {{ transform: translate(0); }}
            20% {{ transform: translate(-2px, 2px); }}
            40% {{ transform: translate(2px, -1px); }}
            60% {{ transform: translate(-1px, -2px); }}
            80% {{ transform: translate(1px, 1px); }}
        }}
    </style>
    """

def status_badge(status):
    colors = {
        "绿色": ("#00ff88", "正常"),
        "黄色": ("#ffcc00", "注意"),
        "红色": ("#ff0044", "危险"),
        "正常": ("#00ff88", "正常"),
        "警告": ("#ffcc00", "警告"),
        "严重": ("#ff0044", "严重"),
        "成功": ("#00ff88", "成功"),
        "部分成功": ("#ffcc00", "部分成功"),
        "失败": ("#ff0044", "失败"),
    }
    color, label = colors.get(status, ("#888888", status))
    return f"""
    <span style="
        display: inline-flex; align-items: center; gap: 6px;
        font-family: 'Orbitron', sans-serif; font-size: 0.75em;
        color: {color}; text-shadow: 0 0 10px {color}40;
    ">
        <span style="
            width: 8px; height: 8px; border-radius: 50%;
            background: {color};
            box-shadow: 0 0 8px {color}, 0 0 12px {color}80;
            animation: pulse 2s infinite;
        "></span>
        {label}
    </span>
    <style>
        @keyframes pulse {{
            0%, 100% {{ opacity: 1; transform: scale(1); }}
            50% {{ opacity: 0.6; transform: scale(0.85); }}
        }}
    </style>
    """

def sci_fi_panel(content, title=None, border_color="#00f0ff"):
    title_html = f"""
    <div style="
        font-family: 'Orbitron', sans-serif;
        color: {border_color};
        font-size: 0.8em;
        letter-spacing: 3px;
        margin-bottom: 8px;
        text-shadow: 0 0 10px {border_color}60;
    ">║ {title}</div>
    """ if title else ""
    return f"""
    <div style="
        background: rgba(10, 10, 40, 0.8);
        border: 1px solid {border_color}40;
        border-radius: 8px;
        padding: 16px;
        margin: 8px 0;
        box-shadow: 0 0 15px {border_color}20, inset 0 0 30px rgba(0,0,0,0.3);
    ">
        {title_html}
        <div style="font-family: 'Roboto Mono', monospace; color: #c0c0e0;">
            {content}
        </div>
    </div>
    """

def scanline_animation():
    return """
    <style>
        .stApp::before {
            content: '';
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: repeating-linear-gradient(
                0deg,
                transparent,
                transparent 2px,
                rgba(0, 240, 255, 0.015) 2px,
                rgba(0, 240, 255, 0.015) 4px
            );
            pointer-events: none;
            z-index: 999999;
            animation: scanlines 8s linear infinite;
        }
        @keyframes scanlines {
            0% { transform: translateY(0); }
            100% { transform: translateY(4px); }
        }
    </style>
    """

def particle_stars():
    return """
    <style>
        .stApp::after {
            content: '';
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background-image:
                radial-gradient(1px 1px at 10% 20%, rgba(255,255,255,0.6), transparent),
                radial-gradient(1px 1px at 30% 60%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1.5px 1.5px at 50% 10%, rgba(255,255,255,0.5), transparent),
                radial-gradient(1px 1px at 70% 40%, rgba(255,255,255,0.3), transparent),
                radial-gradient(1.5px 1.5px at 85% 70%, rgba(255,255,255,0.5), transparent),
                radial-gradient(1px 1px at 15% 85%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1px 1px at 45% 35%, rgba(200,220,255,0.3), transparent),
                radial-gradient(1.5px 1.5px at 60% 80%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1px 1px at 90% 15%, rgba(255,255,255,0.5), transparent),
                radial-gradient(1px 1px at 5% 55%, rgba(200,220,255,0.3), transparent),
                radial-gradient(1px 1px at 25% 45%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1.5px 1.5px at 35% 75%, rgba(255,255,255,0.3), transparent),
                radial-gradient(1px 1px at 55% 25%, rgba(255,255,255,0.5), transparent),
                radial-gradient(1px 1px at 75% 55%, rgba(255,255,255,0.3), transparent),
                radial-gradient(1.5px 1.5px at 80% 90%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1px 1px at 95% 45%, rgba(255,255,255,0.3), transparent),
                radial-gradient(1px 1px at 40% 5%, rgba(255,255,255,0.5), transparent),
                radial-gradient(1.5px 1.5px at 65% 65%, rgba(255,255,255,0.4), transparent),
                radial-gradient(1px 1px at 20% 30%, rgba(200,220,255,0.3), transparent),
                radial-gradient(1px 1px at 88% 35%, rgba(255,255,255,0.5), transparent);
            pointer-events: none;
            z-index: 999998;
            animation: twinkle 4s ease-in-out infinite alternate;
        }
        @keyframes twinkle {
            0% { opacity: 0.7; }
            100% { opacity: 1; }
        }
    </style>
    """
