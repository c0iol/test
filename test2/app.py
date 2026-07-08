import streamlit as st
import random
import time
from datetime import datetime

st.set_page_config(page_title="🪄 魔法命运之球", page_icon="🔮", layout="centered")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #0f0c29, #302b63, #24243e); }
    h1 { color: #fff !important; text-shadow: 0 0 20px rgba(138,43,226,0.8); }
    .stButton>button {
        background: linear-gradient(45deg, #7c3aed, #ec4899);
        color: white; border: none; border-radius: 50px;
        font-size: 20px; font-weight: bold; padding: 15px 40px;
        transition: all 0.3s; width: 100%;
    }
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 30px rgba(124,58,237,0.6);
    }
    .ball-container {
        display: flex; justify-content: center; margin: 20px 0;
    }
    .magic-ball {
        width: 250px; height: 250px; border-radius: 50%;
        background: radial-gradient(circle at 35% 35%, #2d1b69, #0d0a1a);
        box-shadow: 0 0 60px rgba(138,43,226,0.4), inset 0 0 50px rgba(255,255,255,0.05);
        display: flex; align-items: center; justify-content: center;
        position: relative; cursor: pointer; transition: all 0.3s;
        border: 2px solid rgba(138,43,226,0.3);
    }
    .magic-ball.shaking { animation: shake 0.5s ease-in-out; }
    @keyframes shake {
        0%, 100% { transform: rotate(0deg); }
        20% { transform: rotate(-15deg) scale(1.05); }
        40% { transform: rotate(15deg) scale(1.1); }
        60% { transform: rotate(-10deg) scale(1.05); }
        80% { transform: rotate(10deg); }
    }
    .ball-window {
        width: 120px; height: 120px; border-radius: 50%;
        background: radial-gradient(circle at 40% 40%, #1a1040, #0a0620);
        border: 3px solid rgba(138,43,226,0.4);
        display: flex; align-items: center; justify-content: center;
        text-align: center; color: #e0d4ff; font-size: 14px; font-weight: bold;
        padding: 10px; box-shadow: inset 0 0 30px rgba(138,43,226,0.2);
    }
    .sparkle { position: absolute; width: 4px; height: 4px;
        background: white; border-radius: 50%; animation: twinkle 1.5s infinite; }
    @keyframes twinkle {
        0%, 100% { opacity: 0.3; transform: scale(0.8); }
        50% { opacity: 1; transform: scale(1.3); }
    }
    .fortune-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(138,43,226,0.3);
        border-radius: 20px; padding: 30px; margin: 20px 0;
        backdrop-filter: blur(10px); text-align: center;
    }
    .fortune-text {
        font-size: 24px; color: #f0e6ff; line-height: 1.6;
        text-shadow: 0 0 15px rgba(138,43,226,0.3);
    }
    .category-tag {
        display: inline-block; padding: 5px 15px; border-radius: 20px;
        font-size: 12px; margin-bottom: 15px; color: white;
    }
    .footer { position: fixed; bottom: 20px; right: 20px; color: rgba(255,255,255,0.3); font-size: 12px; }
    .stats-box {
        background: rgba(255,255,255,0.03);
        border-radius: 15px; padding: 15px; text-align: center;
        border: 1px solid rgba(138,43,226,0.15);
    }
    .stats-box p { color: rgba(255,255,255,0.6); margin: 0; font-size: 13px; }
    .stats-box .number { color: #a78bfa; font-size: 24px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

FORTUNES = {
    "💖 爱情": [
        "你命中注定的那个人正在给你发消息……📱",
        "今晚会有意想不到的浪漫邂逅！✨",
        "单身不是问题，问题是你在等一个值得的人 💕",
        "你的前任正在后悔中……😏",
        "爱情就像流星，转瞬即逝——但是很美丽！🌟",
        "你暗恋的人其实也对你有好感！👀",
        "真正的爱情就在你身边，只是你还没发现 🫶",
        "你的桃花运正在路上，请准备好发型 💇",
    ],
    "💰 财运": [
        "你将在近期收到一笔意外之财！💵",
        "投资有风险，但今天的你运气不错 🎲",
        "捡到钱的概率：99% 🍀",
        "你的钱包很快就要鼓起来了！💰",
        "财运指数：★★★★★ 快去买彩票！🎰",
        "今天适合请客吃饭，会带来好运 🍜",
        "你可能在沙发缝里发现惊喜 🛋️",
        "财神爷正在往你家赶路 🏃",
    ],
    "🎯 事业": [
        "升职加薪就在眼前！冲鸭！🦆",
        "今天的会议你会大放异彩 🌟",
        "老板其实很欣赏你的才华 👔",
        "你即将收到一个令人兴奋的工作机会 📨",
        "记住：努力的人运气不会太差 💪",
        "适合主动出击，机会不等人！⚡",
        "你的创意今天会得到认可 💡",
        "同事们在背后夸你靠谱 👍",
    ],
    "🍀 运势": [
        "今天宜：吃火锅 🍲 忌：熬夜 📱",
        "幸运数字：7 幸运色：紫色 🟣",
        "出门会遇到一只可爱的猫猫 🐱",
        "今天你的笑容会感染三个人 😊",
        "适合尝试一件你从未做过的事 🚀",
        "宇宙正在为你加油！🌌",
        "今天的一切都会刚刚好 ✨",
        "你的幸运物是：一杯奶茶 🧋",
    ],
}

if "history" not in st.session_state:
    st.session_state.history = []
if "count" not in st.session_state:
    st.session_state.count = 0
if "show_result" not in st.session_state:
    st.session_state.show_result = False
if "current_fortune" not in st.session_state:
    st.session_state.current_fortune = ("🍀 运势", "点击按钮，探索你的命运 ✨")
if "shaking" not in st.session_state:
    st.session_state.shaking = False

st.markdown("<h1 style='text-align: center;'>🔮 魔法命运之球</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: rgba(255,255,255,0.5); margin-bottom: 30px;'>点击按钮，命运之球将揭示你的未来</p>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    ball_class = "magic-ball shaking" if st.session_state.shaking else "magic-ball"
    sparkles = "".join(
        f'<div class="sparkle" style="top:{random.randint(5, 90)}%;left:{random.randint(5, 90)}%;animation-delay:{random.random()}s;"></div>'
        for _ in range(12)
    )
    fortune_display = st.session_state.current_fortune[1]
    st.markdown(
        f'<div class="ball-container">'
        f'  <div class="{ball_class}" id="magic-ball">'
        f'    {sparkles}'
        f'    <div class="ball-window">{fortune_display}</div>'
        f'  </div>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

btn_col1, btn_col2, btn_col3 = st.columns([1, 2, 1])
with btn_col2:
    if st.button("🔮 摇一摇，告诉我命运！", use_container_width=True):
        st.session_state.shaking = True
        time.sleep(0.5)

        cat = random.choice(list(FORTUNES.keys()))
        fortune = random.choice(FORTUNES[cat])
        st.session_state.current_fortune = (cat, fortune)
        st.session_state.count += 1
        st.session_state.history.append((cat, fortune, datetime.now().strftime("%H:%M:%S")))
        st.session_state.show_result = True
        st.session_state.shaking = False
        st.rerun()

if st.session_state.show_result:
    cat, fortune, *_ = st.session_state.current_fortune
    cat_colors = {
        "💖 爱情": "linear-gradient(45deg, #ec4899, #f472b6)",
        "💰 财运": "linear-gradient(45deg, #f59e0b, #fbbf24)",
        "🎯 事业": "linear-gradient(45deg, #3b82f6, #60a5fa)",
        "🍀 运势": "linear-gradient(45deg, #10b981, #34d399)",
    }
    color = cat_colors.get(cat, "linear-gradient(45deg, #7c3aed, #a78bfa)")

    st.markdown(
        f'<div class="fortune-card">'
        f'  <div class="category-tag" style="background: {color};">{cat}</div>'
        f'  <div class="fortune-text">✨ {fortune} ✨</div>'
        f'</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.history:
        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander("📜 命运记录本", expanded=False):
            for i, (c, f, t) in enumerate(reversed(st.session_state.history[-10:]), 1):
                st.markdown(f"**#{st.session_state.count - i + 1}** [{t}] {c} — _{f}_")

col_a, col_b, col_c = st.columns(3)
with col_b:
    st.markdown(
        f'<div class="stats-box">'
        f'  <p>已窥探命运</p>'
        f'  <p class="number">{st.session_state.count}</p>'
        f'  <p>次</p>'
        f'</div>',
        unsafe_allow_html=True,
    )

st.markdown(
    '<div class="footer">⚡ Powered by Streamlit & 宇宙的神秘力量</div>',
    unsafe_allow_html=True,
)
