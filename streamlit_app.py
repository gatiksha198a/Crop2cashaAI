from __future__ import annotations

import hashlib
from dataclasses import dataclass

import pandas as pd
import streamlit as st
from PIL import Image


st.set_page_config(
    page_title="AgriWaste → Profit AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)


WASTE_DATA = {
    "Rice Straw": {"rate": 6.8, "cost": 1.35, "co2": 1.46, "emoji": "🌾", "product": "Mushroom Farming"},
    "Wheat Straw": {"rate": 5.9, "cost": 1.20, "co2": 1.38, "emoji": "🌾", "product": "Organic Compost"},
    "Corn Husk": {"rate": 7.2, "cost": 1.45, "co2": 1.21, "emoji": "🌽", "product": "Animal Feed Blocks"},
    "Sugarcane Bagasse": {"rate": 4.8, "cost": 1.05, "co2": 1.08, "emoji": "🎋", "product": "Biomass Fuel"},
    "Cotton Stalk": {"rate": 6.1, "cost": 1.30, "co2": 1.32, "emoji": "☁️", "product": "Biochar"},
    "Mustard Residue": {"rate": 5.5, "cost": 1.10, "co2": 1.29, "emoji": "🌼", "product": "Compost"},
    "Maize Stalk": {"rate": 6.4, "cost": 1.25, "co2": 1.24, "emoji": "🌽", "product": "Biomass Pellets"},
}


BUYERS = pd.DataFrame(
    [
        ["GreenFuel Punjab", "Biomass Energy", "₹8.50/kg", "12.4 km", 4.8],
        ["Dharti Organics", "Organic Compost", "₹7.80/kg", "18.7 km", 4.6],
        ["EcoBoard Industries", "Packaging Board", "₹9.20/kg", "31.2 km", 4.9],
        ["Kisan Mushroom Co.", "Mushroom Farming", "₹10.10/kg", "43.5 km", 4.7],
    ],
    columns=["Buyer", "Industry", "Price", "Distance", "Rating"],
)


@dataclass
class Prediction:
    waste_type: str
    confidence: float


def detect_waste(image_bytes: bytes, uploaded_name: str = "") -> Prediction:
    """Deterministic demo detector for Streamlit Cloud.

    Replace this with a TFLite or hosted model when a trained dataset is available.
    Filename hints make demo testing predictable; otherwise the image hash chooses a
    stable class so the rest of the app remains fully functional.
    """
    name = uploaded_name.lower()
    for waste in WASTE_DATA:
        tokens = waste.lower().replace("sugarcane", "sugar").split()
        if any(token in name for token in tokens):
            return Prediction(waste, 94.6)
    index = int(hashlib.sha256(image_bytes).hexdigest(), 16) % len(WASTE_DATA)
    waste = list(WASTE_DATA)[index]
    return Prediction(waste, 88.0 + (index % 7))


def profit_for(waste: str, quantity: float):
    data = WASTE_DATA[waste]
    revenue = quantity * data["rate"]
    cost = quantity * data["cost"]
    profit = revenue - cost
    return {
        "revenue": revenue,
        "cost": cost,
        "profit": profit,
        "co2": quantity * data["co2"],
        "score": min(97, int(72 + data["rate"] * 3)),
    }


st.markdown(
    """
    <style>
    .stApp {background: linear-gradient(180deg,#fbfdfb 0,#f1f8f3 100%);}
    .hero {padding: 1.4rem 1.6rem; border-radius: 28px; color:white;
           background: linear-gradient(120deg,#0f3c2d,#0aa162); box-shadow:0 18px 45px #0b6c4433;}
    .hero h1 {font-size: 2.6rem; margin:0 0 .35rem 0;}
    .pill {display:inline-block; padding:.35rem .7rem; border-radius:999px; background:#eafff2; color:#087a4e; font-weight:800; font-size:.78rem;}
    .metric-card {padding:1rem; border:1px solid #dce9e0; border-radius:20px; background:white; box-shadow:0 8px 28px #244d3a12;}
    .buyer-card {padding:1rem; border-radius:18px; background:white; border:1px solid #dce9e0; margin-bottom:.7rem;}
    .road {text-align:center; padding:1rem; background:white; border:1px solid #dce9e0; border-radius:18px;}
    </style>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:
    st.markdown("## 🌾 AgriWaste AI")
    lang = st.radio("Language / भाषा / ਭਾਸ਼ਾ", ["English", "Hindi", "Punjabi"], horizontal=False)
    state = st.selectbox("State", ["Punjab", "Haryana", "Uttar Pradesh", "Rajasthan", "Madhya Pradesh"])
    st.success("🟢 Offline AI Ready")
    st.caption("Waste Detection • Voice Assistant • Profit Estimation • Scheme Recommendations")


st.markdown(
    """
    <div class="hero">
      <span class="pill">AI-POWERED FARMER DEMO</span>
      <h1>AgriWaste → Profit AI</h1>
      <p>Upload or click a crop-waste photo, detect the waste type, calculate profit, find buyers, and measure carbon impact.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")
scan_col, calc_col = st.columns([1, 1], gap="large")

with scan_col:
    st.subheader("📸 AI Waste Scanner")
    mode = st.radio("Image source", ["Upload image", "Click photo"], horizontal=True)
    image_file = st.file_uploader("Choose crop waste image", type=["jpg", "jpeg", "png", "webp"]) if mode == "Upload image" else st.camera_input("Take a crop waste photo")

    prediction: Prediction | None = None
    if image_file:
        image_bytes = image_file.getvalue()
        st.image(Image.open(image_file), caption="Selected crop waste image", use_container_width=True)
        prediction = detect_waste(image_bytes, getattr(image_file, "name", "camera-photo.jpg"))
        st.success(f"{WASTE_DATA[prediction.waste_type]['emoji']} Detected: {prediction.waste_type} — {prediction.confidence:.1f}% confidence")
        st.caption("If the model prediction is wrong, select the correct waste type before calculating.")

with calc_col:
    st.subheader("💰 Profit Calculator")
    default_waste = prediction.waste_type if prediction else "Rice Straw"
    waste = st.selectbox("Detected / selected waste type", list(WASTE_DATA), index=list(WASTE_DATA).index(default_waste))
    quantity = st.number_input("Quantity available (kg)", min_value=1.0, value=500.0, step=25.0)
    result = profit_for(waste, quantity)

    m1, m2, m3 = st.columns(3)
    m1.metric("Expected Profit", f"₹{result['profit']:,.0f}", "AI estimate")
    m2.metric("Revenue", f"₹{result['revenue']:,.0f}")
    m3.metric("CO₂ Saved", f"{result['co2']:,.0f} kg")
    st.progress(result["score"] / 100, text=f"Profit score: {result['score']}%")
    st.info(f"Recommended conversion: {WASTE_DATA[waste]['product']} in {state}.")

st.write("")
st.subheader("🧭 Waste-to-Profit Roadmap")
steps = [
    (WASTE_DATA[waste]["emoji"], "Waste", waste),
    ("⚙️", "Processing", "Clean, dry, bale"),
    ("🏭", "Product", WASTE_DATA[waste]["product"]),
    ("🛒", "Marketplace", "Verified buyers"),
    ("₹", "Profit", f"₹{result['profit']:,.0f}"),
]
road_cols = st.columns(5)
for col, (emoji, title, detail) in zip(road_cols, steps):
    col.markdown(f"<div class='road'><h2>{emoji}</h2><b>{title}</b><br/><small>{detail}</small></div>", unsafe_allow_html=True)

st.write("")
dash_col, buyer_col = st.columns([1.15, 1], gap="large")
with dash_col:
    st.subheader("📈 Analytics Dashboard")
    demand = pd.DataFrame({"Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"], "Demand": [62, 68, 65, 76, 82, 91]})
    st.line_chart(demand, x="Month", y="Demand", height=260)
    st.bar_chart(pd.DataFrame({"Waste Type": list(WASTE_DATA)[:5], "Profit/kg": [WASTE_DATA[x]["rate"] - WASTE_DATA[x]["cost"] for x in list(WASTE_DATA)[:5]]}), x="Waste Type", y="Profit/kg")

with buyer_col:
    st.subheader("🏭 Smart Marketplace")
    for _, row in BUYERS.iterrows():
        st.markdown(
            f"<div class='buyer-card'><b>{row.Buyer}</b> ⭐ {row.Rating}<br/>"
            f"<small>{row.Industry} • {row.Distance}</small><h3>{row.Price}</h3>"
            f"📞 Call &nbsp;&nbsp; 💬 WhatsApp &nbsp;&nbsp; 🧭 Navigate</div>",
            unsafe_allow_html=True,
        )

st.write("")
st.subheader("🤖 Kheti Mitra AI Assistant")
question = st.text_input("Ask about profit, buyers, schemes, or waste reuse", "What can I do with rice straw?")
if question:
    st.chat_message("assistant").write(
        f"For {quantity:,.0f} kg of {waste}, the best option is **{WASTE_DATA[waste]['product']}**. "
        f"Estimated profit is **₹{result['profit']:,.0f}** and carbon saved is **{result['co2']:,.0f} kg CO₂**."
    )

st.caption("Demo note: image detection is deterministic until you attach a trained MobileNetV2/TFLite model artifact.")
