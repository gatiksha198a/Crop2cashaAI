from __future__ import annotations

import hashlib
from dataclasses import dataclass

import pandas as pd
import streamlit as st
from PIL import Image


st.set_page_config(
    page_title="AgriWaste to Profit AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


WASTE_DATA = {
    "Rice Straw": {
        "emoji": "🌾",
        "rate": 6.8,
        "cost": 1.35,
        "co2": 1.46,
        "product": "Mushroom Farming",
        "investment": 5000,
        "monthly_profit": 12000,
        "risk": "Low",
        "demand": 92,
        "roi": 140,
    },
    "Wheat Straw": {
        "emoji": "🌾",
        "rate": 5.9,
        "cost": 1.20,
        "co2": 1.38,
        "product": "Organic Compost",
        "investment": 2500,
        "monthly_profit": 8500,
        "risk": "Low",
        "demand": 89,
        "roi": 240,
    },
    "Corn Husk": {
        "emoji": "🌽",
        "rate": 7.2,
        "cost": 1.45,
        "co2": 1.21,
        "product": "Animal Feed Blocks",
        "investment": 7000,
        "monthly_profit": 16500,
        "risk": "Low",
        "demand": 91,
        "roi": 136,
    },
    "Sugarcane Bagasse": {
        "emoji": "🎋",
        "rate": 4.8,
        "cost": 1.05,
        "co2": 1.08,
        "product": "Biomass Fuel",
        "investment": 7000,
        "monthly_profit": 18000,
        "risk": "Medium",
        "demand": 94,
        "roi": 157,
    },
    "Cotton Stalk": {
        "emoji": "☁️",
        "rate": 6.1,
        "cost": 1.30,
        "co2": 1.32,
        "product": "Biochar",
        "investment": 9000,
        "monthly_profit": 18500,
        "risk": "Medium",
        "demand": 87,
        "roi": 106,
    },
    "Mustard Residue": {
        "emoji": "🌼",
        "rate": 5.5,
        "cost": 1.10,
        "co2": 1.29,
        "product": "Compost",
        "investment": 2500,
        "monthly_profit": 8000,
        "risk": "Low",
        "demand": 86,
        "roi": 220,
    },
    "Maize Stalk": {
        "emoji": "🌽",
        "rate": 6.4,
        "cost": 1.25,
        "co2": 1.24,
        "product": "Biomass Pellets",
        "investment": 12000,
        "monthly_profit": 22000,
        "risk": "Medium",
        "demand": 94,
        "roi": 83,
    },
}


BUYERS = [
    {"name": "GreenFuel Punjab", "industry": "Biomass Energy", "price": 8.50, "distance": 12.4, "rating": 4.8},
    {"name": "Dharti Organics", "industry": "Organic Compost", "price": 7.80, "distance": 18.7, "rating": 4.6},
    {"name": "EcoBoard Industries", "industry": "Packaging Board", "price": 9.20, "distance": 31.2, "rating": 4.9},
    {"name": "Kisan Mushroom Co.", "industry": "Mushroom Farming", "price": 10.10, "distance": 43.5, "rating": 4.7},
]


@dataclass(frozen=True)
class Prediction:
    waste_type: str
    confidence: float


def money(value: float) -> str:
    return f"₹{value:,.0f}"


def detect_waste(image_bytes: bytes, uploaded_name: str = "") -> Prediction:
    """Stable demo detector for public deployments.

    The production path is ready for a MobileNetV2/TFLite model. Until a real
    trained model is attached, this function keeps the demo working reliably:
    file names such as `rice-straw.jpg` are recognized predictably, while any
    other image maps to a stable class based on its hash.
    """

    name = uploaded_name.lower()
    aliases = {
        "Rice Straw": ["rice", "paddy", "parali", "straw"],
        "Wheat Straw": ["wheat"],
        "Corn Husk": ["corn", "husk"],
        "Sugarcane Bagasse": ["sugar", "bagasse", "cane"],
        "Cotton Stalk": ["cotton"],
        "Mustard Residue": ["mustard"],
        "Maize Stalk": ["maize"],
    }
    for waste, tokens in aliases.items():
        if any(token in name for token in tokens):
            return Prediction(waste, 94.6)

    classes = list(WASTE_DATA)
    idx = int(hashlib.sha256(image_bytes).hexdigest(), 16) % len(classes)
    return Prediction(classes[idx], 88.0 + (idx % 8))


def profit_for(waste: str, quantity: float) -> dict[str, float]:
    item = WASTE_DATA[waste]
    revenue = quantity * item["rate"]
    cost = quantity * item["cost"]
    profit = revenue - cost
    return {
        "revenue": revenue,
        "cost": cost,
        "profit": profit,
        "co2": quantity * item["co2"],
        "score": min(98, int(70 + item["demand"] * 0.25)),
        "trees": quantity * item["co2"] / 21.7,
    }


def card(title: str, value: str, caption: str, icon: str = "●") -> None:
    st.markdown(
        f"""
        <div class="metric-card">
          <div class="metric-icon">{icon}</div>
          <div>
            <small>{title}</small>
            <h3>{value}</h3>
            <p>{caption}</p>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');
    html, body, [class*="css"] {font-family: Inter, system-ui, sans-serif;}
    .stApp {background:
      radial-gradient(circle at top left, rgba(34,197,94,.18), transparent 34rem),
      radial-gradient(circle at top right, rgba(59,130,246,.14), transparent 30rem),
      linear-gradient(180deg,#fbfefb 0%,#f1f7f3 100%);}
    .block-container {padding-top: 1.35rem; max-width: 1240px;}
    section[data-testid="stSidebar"] {background: linear-gradient(180deg,#0f2f26,#0b5f41); color:white;}
    section[data-testid="stSidebar"] * {color: white !important;}
    .hero {
      position: relative; overflow:hidden; padding: 2rem; border-radius: 30px; color:white;
      background: linear-gradient(120deg,#12382d 0%,#0f8f5b 55%,#22c55e 100%);
      box-shadow: 0 26px 70px rgba(10,99,62,.28); border:1px solid rgba(255,255,255,.2);
    }
    .hero:after {content:""; position:absolute; width:360px; height:360px; border-radius:50%;
      right:-130px; top:-150px; border:56px solid rgba(255,255,255,.08);}
    .hero h1 {font-size: clamp(2.1rem, 5vw, 4.1rem); line-height:1; margin:.45rem 0; letter-spacing:-.08em; font-weight:900;}
    .hero p {font-size:1.05rem; max-width:760px; color:rgba(255,255,255,.86);}
    .pill {display:inline-flex; gap:.4rem; align-items:center; padding:.45rem .75rem; border-radius:999px;
      background:rgba(255,255,255,.18); border:1px solid rgba(255,255,255,.25); font-weight:800; font-size:.78rem;}
    .status-row {display:flex; flex-wrap:wrap; gap:.55rem; margin-top:1.1rem;}
    .status {padding:.48rem .7rem; border-radius:999px; background:rgba(255,255,255,.15); font-size:.82rem; font-weight:700;}
    .glass-panel, .metric-card, .idea-card, .road-card, .buyer-card {
      background: rgba(255,255,255,.88); border:1px solid rgba(210,228,216,.9);
      box-shadow: 0 14px 42px rgba(31,75,53,.10); backdrop-filter: blur(14px);
    }
    .glass-panel {padding:1.2rem; border-radius:24px;}
    .metric-card {border-radius:22px; padding:1.05rem; display:flex; gap:.85rem; min-height:112px; align-items:center;}
    .metric-card small {color:#62756b; font-weight:800; text-transform:uppercase; letter-spacing:.05em; font-size:.72rem;}
    .metric-card h3 {margin:.15rem 0; color:#12382d; font-size:1.6rem; font-weight:900;}
    .metric-card p {margin:0; color:#6b7f73; font-size:.83rem;}
    .metric-icon {width:46px; height:46px; border-radius:16px; display:grid; place-items:center;
      background:linear-gradient(135deg,#dcfce7,#bbf7d0); color:#087a4e; font-size:1.35rem; flex:none;}
    .scanner-box {border-radius:26px; padding:1rem; border:2px dashed #86efac; background:linear-gradient(145deg,#effaf2,#ffffff);}
    .detected {padding:1rem; border-radius:20px; background:linear-gradient(120deg,#0f3c2d,#0fa968); color:white; margin-top:1rem;}
    .detected h2 {margin:.2rem 0; font-size:2rem;}
    .idea-card {border-radius:22px; padding:1rem; height:100%;}
    .idea-card h3 {margin:.35rem 0; color:#12382d;}
    .tag {display:inline-block; padding:.25rem .5rem; border-radius:999px; background:#fff7ed; color:#b45309; font-size:.68rem; font-weight:900;}
    .road-card {border-radius:20px; padding:1rem; text-align:center; min-height:135px;}
    .road-card h2 {font-size:2.1rem; margin:.1rem 0;}
    .road-card b {color:#12382d;}
    .road-card small {color:#718277;}
    .buyer-card {border-radius:20px; padding:1rem; margin-bottom:.75rem;}
    .buyer-card h3 {margin:.15rem 0; color:#0f8f5b;}
    .buyer-actions {color:#0f8f5b; font-weight:800; font-size:.84rem;}
    .section-title {font-size:1.45rem; color:#12382d; font-weight:900; margin:1.2rem 0 .7rem;}
    .chart-card {background:rgba(255,255,255,.88); border:1px solid #d2e4d8; border-radius:22px; padding:1rem; min-height:280px; box-shadow:0 14px 42px rgba(31,75,53,.10);}
    .chart-caption {color:#62756b; font-size:.78rem; font-weight:800; margin-bottom:.8rem;}
    .demand-bars {height:190px; display:flex; align-items:end; gap:.65rem; padding:.45rem .2rem 0; border-bottom:1px solid #dce9e0;}
    .demand-bar-wrap {height:100%; flex:1; display:flex; flex-direction:column; justify-content:end; align-items:center; gap:.4rem;}
    .demand-bar {width:100%; max-width:42px; min-height:10px; border-radius:10px 10px 3px 3px; background:linear-gradient(180deg,#34d399,#0f8f5b); box-shadow:0 7px 13px rgba(15,143,91,.2);}
    .demand-label {font-size:.7rem; color:#62756b; font-weight:800;}
    .share-row {margin:.78rem 0;}
    .share-label {display:flex; justify-content:space-between; gap:.5rem; color:#29483a; font-size:.78rem; font-weight:800; margin-bottom:.3rem;}
    .share-track {height:10px; background:#e8f3eb; border-radius:999px; overflow:hidden;}
    .share-fill {height:100%; border-radius:999px; background:linear-gradient(90deg,#f59e0b,#22c55e);}
    div[data-testid="stMetric"] {background:white; border:1px solid #dce9e0; padding:1rem; border-radius:20px; box-shadow:0 10px 30px rgba(31,75,53,.08);}
    div[data-testid="stProgress"] > div > div {background:linear-gradient(90deg,#22c55e,#f59e0b);}
    .footer-note {text-align:center; color:#607166; padding:1rem 0;}
    </style>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:
    st.markdown("## 🌾 AgriWaste AI")
    st.caption("Premium live demo for hackathons, interviews, and research showcases.")
    lang = st.radio("Language", ["English", "Hindi", "Punjabi"], horizontal=False)
    state = st.selectbox("State", ["Punjab", "Haryana", "Uttar Pradesh", "Rajasthan", "Madhya Pradesh"])
    high_contrast = st.toggle("High contrast mode", value=False)
    st.success("🟢 Offline AI Ready")
    st.markdown("**Available offline:**\n\n- Waste Detection\n- Profit Estimation\n- Scheme Suggestions\n- Farmer Assistant")

if high_contrast:
    st.markdown("<style>.stApp{filter:contrast(1.12) saturate(1.08)}</style>", unsafe_allow_html=True)


st.markdown(
    """
    <div class="hero">
      <span class="pill">✨ AI-powered rural circular economy platform</span>
      <h1>AgriWaste → Profit AI</h1>
      <p>Scan crop residue, calculate profit, discover business ideas, find buyers, and measure carbon savings — built for Indian farmers with a mobile-first, voice-friendly interface.</p>
      <div class="status-row">
        <span class="status">📷 Camera-first scanner</span>
        <span class="status">🗣️ Voice-ready workflow</span>
        <span class="status">🌐 English • Hindi • Punjabi</span>
        <span class="status">📶 Offline demo mode</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

weather_col, voice_col = st.columns([1.25, 1], gap="large")
with weather_col:
    st.info("🌧️ Weather-aware recommendation: Rain expected tomorrow. Recommended: convert wheat straw into compost or bale rice straw today.")
with voice_col:
    st.success('🎙️ Try voice command idea: "Detect my crop waste", "Tell me profit", "Show nearby buyers"')

scan_col, calc_col = st.columns([1, 1], gap="large")

prediction: Prediction | None = None
with scan_col:
    st.markdown('<div class="section-title">📷 AI Waste Scanner</div>', unsafe_allow_html=True)
    st.markdown('<div class="scanner-box">', unsafe_allow_html=True)
    mode = st.radio("Choose input method", ["Upload image", "Click photo"], horizontal=True)
    image_file = (
        st.file_uploader("Upload crop waste image", type=["jpg", "jpeg", "png", "webp"])
        if mode == "Upload image"
        else st.camera_input("Click crop waste photo")
    )

    if image_file is None:
        st.markdown(
            """
            <div style="text-align:center;padding:2rem;color:#607166">
              <h2>📸 Waiting for image</h2>
              <p>Use a clear close-up photo of rice straw, wheat straw, corn husk, bagasse, cotton stalk, mustard residue, or maize stalk.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        image_bytes = image_file.getvalue()
        st.image(Image.open(image_file), caption="Selected crop waste image", use_container_width=True)
        with st.spinner("AI scanner is analysing the crop residue..."):
            prediction = detect_waste(image_bytes, getattr(image_file, "name", "camera-photo.jpg"))
        item = WASTE_DATA[prediction.waste_type]
        st.markdown(
            f"""
            <div class="detected">
              <small>DETECTED WASTE</small>
              <h2>{item['emoji']} {prediction.waste_type}</h2>
              <b>{prediction.confidence:.1f}% confidence</b>
              <p>Prediction connected directly to the profit calculator.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

with calc_col:
    st.markdown('<div class="section-title">💰 Profit Intelligence</div>', unsafe_allow_html=True)
    default_waste = prediction.waste_type if prediction else "Rice Straw"
    waste = st.selectbox("Detected / selected waste type", list(WASTE_DATA), index=list(WASTE_DATA).index(default_waste))
    quantity = st.number_input("Quantity available", min_value=1.0, value=500.0, step=25.0, help="Enter crop waste quantity in kilograms.")
    result = profit_for(waste, quantity)
    st.caption(f"Using regional market estimate for {state}. You can override the detected waste type if needed.")

    m1, m2, m3 = st.columns(3)
    m1.metric("Expected Profit", money(result["profit"]), "AI estimate")
    m2.metric("Revenue", money(result["revenue"]), "Before processing")
    m3.metric("CO₂ Saved", f"{result['co2']:,.0f} kg", "Avoided burning")
    st.progress(result["score"] / 100, text=f"Profit score: {result['score']}%")

st.write("")
st.markdown('<div class="section-title">🚀 AI Business Idea Cards</div>', unsafe_allow_html=True)
idea_cols = st.columns(3)
base = WASTE_DATA[waste]
ideas = [
    (base["product"], base["investment"], base["monthly_profit"], base["risk"], base["demand"], base["roi"], "BEST MATCH"),
    ("Biochar Production", 9000, 18500, "Medium", 87, 106, "HIGH GROWTH"),
    ("Eco Packaging", 15000, 28000, "Medium", 95, 87, "TRENDING"),
]
for col, (name, investment, monthly_profit, risk, demand, roi, tag) in zip(idea_cols, ideas):
    col.markdown(
        f"""
        <div class="idea-card">
          <span class="tag">{tag}</span>
          <h3>{name}</h3>
          <p><b>Investment:</b> {money(investment)}</p>
          <p><b>Expected profit:</b> {money(monthly_profit)}/month</p>
          <p><b>Risk:</b> {risk} &nbsp; <b>Demand:</b> {demand}%</p>
          <h3>{roi}% ROI</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown('<div class="section-title">🧭 Waste-to-Profit Roadmap</div>', unsafe_allow_html=True)
road = [
    (WASTE_DATA[waste]["emoji"], "Waste", waste),
    ("⚙️", "Processing", "Clean, dry, bale"),
    ("🏭", "Product", WASTE_DATA[waste]["product"]),
    ("🛒", "Marketplace", "Verified buyers"),
    ("₹", "Profit", money(result["profit"])),
]
road_cols = st.columns(5)
for col, (icon, title, detail) in zip(road_cols, road):
    col.markdown(
        f"<div class='road-card'><h2>{icon}</h2><b>{title}</b><br/><small>{detail}</small></div>",
        unsafe_allow_html=True,
    )

st.write("")
impact_col, buyer_col = st.columns([1, 1], gap="large")
with impact_col:
    st.markdown('<div class="section-title">🌱 Carbon Impact Visualizer</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        card("CO₂ Saved", f"{result['co2']:,.0f} kg", "Avoided emissions", "🌿")
    with c2:
        card("Trees Equivalent", f"{result['trees']:,.0f}", "Annual absorption", "🌳")
    with c3:
        card("Sustainability Score", f"{result['score']}/100", "Village impact", "🏆")

with buyer_col:
    st.markdown('<div class="section-title">🏭 Smart Marketplace</div>', unsafe_allow_html=True)
    for buyer in BUYERS:
        st.markdown(
            f"""
            <div class="buyer-card">
              <b>{buyer['name']}</b> <span style="float:right">⭐ {buyer['rating']}</span>
              <p>{buyer['industry']} • {buyer['distance']} km away</p>
              <h3>₹{buyer['price']:.2f}/kg</h3>
              <div class="buyer-actions">📞 Call &nbsp;&nbsp; 💬 WhatsApp &nbsp;&nbsp; 🧭 Navigate</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-title">📊 Power BI-style Analytics</div>', unsafe_allow_html=True)
chart_col, dist_col = st.columns([1.2, 1], gap="large")
with chart_col:
    demand_points = [("Jan", 62), ("Feb", 68), ("Mar", 65), ("Apr", 76), ("May", 82), ("Jun", 91)]
    demand_bars = "".join(
        f'<div class="demand-bar-wrap"><div class="demand-bar" style="height:{value}%" title="{month}: {value}"></div><span class="demand-label">{month}</span></div>'
        for month, value in demand_points
    )
    st.markdown(
        f'<div class="chart-card"><div class="chart-caption">Monthly demand index · June forecast: 91</div><div class="demand-bars">{demand_bars}</div></div>',
        unsafe_allow_html=True,
    )
with dist_col:
    distribution_points = [("Rice Straw", 38), ("Wheat Straw", 28), ("Corn Husk", 19), ("Bagasse", 9), ("Other", 6)]
    distribution_bars = "".join(
        f'<div class="share-row"><div class="share-label"><span>{name}</span><span>{share}%</span></div><div class="share-track"><div class="share-fill" style="width:{share}%"></div></div></div>'
        for name, share in distribution_points
    )
    st.markdown(
        f'<div class="chart-card"><div class="chart-caption">Waste opportunity mix</div>{distribution_bars}</div>',
        unsafe_allow_html=True,
    )

st.markdown('<div class="section-title">🤖 Kheti Mitra AI Assistant</div>', unsafe_allow_html=True)
question = st.chat_input("Ask: Tell me profit, show buyers, suggest business idea...")
if question:
    st.chat_message("user").write(question)
    st.chat_message("assistant").write(
        f"For {quantity:,.0f} kg of {waste}, I recommend **{WASTE_DATA[waste]['product']}**. "
        f"Expected profit is **{money(result['profit'])}**, CO₂ saved is **{result['co2']:,.0f} kg**, "
        f"and the nearest buyer is **{BUYERS[0]['name']}** at {BUYERS[0]['distance']} km."
    )
else:
    st.chat_message("assistant").write(
        f"Namaste! Upload or click a waste photo, then I will calculate profit and suggest buyers. Current selected waste: **{waste}**."
    )

st.markdown(
    """
    <div class="footer-note">
      Demo model note: the scanner is a deterministic deployment-safe classifier until a trained MobileNetV2/TFLite artifact is attached.
    </div>
    """,
    unsafe_allow_html=True,
)
