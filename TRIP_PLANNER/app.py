import streamlit as st
import pandas as pd

from utils.image_api import get_place_image
from utils.weather_api import get_weather
from utils.recommender import generate_itinerary

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="AI Trip Planner", layout="wide")

# ---------------- MODERN UI ----------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #f0f4ff, #e6ecff);
    font-family: 'Segoe UI', sans-serif;
}

/* Title */
h1 {
    text-align: center;
    font-weight: 700;
}

/* Cards */
.card {
    padding: 12px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid #e5e7eb;
    transition: all 0.3s ease;
}
.card {
    text-align: center;
    padding: 10px;
}
.card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg,#2563eb,#4f46e5);
    color: white;
    font-weight: 600;
}

/* Spacing */
.block-container {
    padding-top: 2rem;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("🌍 AI Trip Planner")
st.markdown("<center>Smart travel planning in seconds ✨</center>", unsafe_allow_html=True)

# ---------------- INPUTS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    budget = st.slider("💰 Budget", 1000, 100000, 10000)

with col2:
    days = st.slider("📅 Days", 1, 10, 3)

with col3:
    interest = st.selectbox(
        "🎯 Interest",
        ["Adventure","Nature","Shopping","Relaxation","Historic"]
    )

# ---------------- FUNCTIONS ----------------
def suggest_destinations(budget, interest):
    df = pd.read_csv("data/places.csv")

    df = df[df['type'].str.lower().str.contains(interest.lower(), na=False)]

    avg_cost = df.groupby("city")["cost"].mean().reset_index()
    avg_cost = avg_cost[avg_cost["cost"] <= budget / 2]

    return avg_cost.sort_values(by="cost").head(6)["city"].tolist()


# 🔥 NEW: HOTEL FUNCTION
def recommend_hotels(city, budget, days):
    df = pd.read_csv("data/hotels.csv")

    df['city'] = df['city'].str.lower()
    city = city.lower()

    df = df[df['city'] == city]

    if df.empty:
        return pd.DataFrame()

    df['total'] = df['price_per_night'] * days

    filtered = df[df['total'] <= budget]

    # fallback if nothing in budget
    if filtered.empty:
        filtered = df.sort_values(by="price_per_night").head(3)

    return filtered.sort_values(by="rating", ascending=False).head(3)


def explain_plan(city, budget, days, interest, total_cost):
    explanation = f"""
### 🤖 Why this plan?

This trip to **{city}** is designed specifically for a **{interest.lower()}** experience.

• The selected places match your interest in **{interest.lower()} activities**  
• The itinerary is balanced across **{days} days** to avoid travel fatigue  
• Total estimated cost is **₹{total_cost}**, which is {"within" if total_cost <= budget else "slightly above"} your budget  

💡 Smart Planning:
• Mix of popular + hidden gems  
• Optimized daily travel distance  
• Budget-friendly activity selection  

✨ This ensures you get maximum experience without overspending.
"""
    return explanation

# ---------------- DESTINATIONS ----------------
st.markdown("## ✨ Recommended Destinations")

cities = suggest_destinations(budget, interest)

if cities:
    cols = st.columns(len(cities))

    for i, city in enumerate(cities):
        with cols[i]:
            st.markdown('<div class="card">', unsafe_allow_html=True)

            st.image(get_place_image(city), use_container_width=True)
            st.markdown(f"### {city}")

            if st.button(f"Explore {city}", key=city):
                st.session_state["city"] = city

            st.markdown('</div>', unsafe_allow_html=True)

# ---------------- SHOW PLAN ----------------
if "city" in st.session_state:

    city = st.session_state["city"]

    st.divider()
    st.subheader(f"🌍 {city}")

    col1, col2 = st.columns(2)

    with col1:
        st.image(get_place_image(city), use_container_width=True)

    with col2:
        temp, desc = get_weather(city)
        if temp:
            st.success(f"🌦️ {temp}°C - {desc}")

        st.write(f"💰 Budget: ₹{budget}")
        st.write(f"📅 Days: {days}")
        st.write(f"🎯 Interest: {interest}")

    # -------- ITINERARY --------
    plan = generate_itinerary(city, days, budget, "Bus", interest)

    st.markdown("## 🧠 Smart Itinerary")

    total_cost = 0

    if isinstance(plan[0], str):
        st.error(plan[0])
    else:
        for i, day in enumerate(plan):
            st.markdown(f"### 📅 Day {i+1}")

            cols = st.columns(len(day))

            for j, item in enumerate(day):
                with cols[j]:
                    st.markdown('<div class="card">', unsafe_allow_html=True)

                    # 🔥 FIX IMAGE SIZE
                    st.image(get_place_image(item['place']), width=300)

                    st.write(item['place'])
                    st.caption(item['activity'])
                    st.write(f"₹{item['cost']}")

                    st.markdown('</div>', unsafe_allow_html=True)

                    total_cost += item['cost']

    st.success(f"💰 Total Estimated Cost: ₹{total_cost}")

    # -------- AI EXPLANATION --------
    st.markdown(explain_plan(city, budget, days, interest, total_cost))

    # -------- HOTEL RECOMMENDATIONS --------

    # -------- MAP --------
 