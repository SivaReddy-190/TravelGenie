import streamlit as st
import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.constants import APP_NAME, APP_ICON, CURRENCY_SYMBOL, DEFAULT_BUDGET, DEFAULT_DAYS, TRAVEL_STYLES, POPULAR_DESTINATIONS
from ai.itinerary_generator import generate_itinerary
from ai.chatbot import chat_with_genie
from ai.recommendations import get_smart_recommendations
from api.weather_api import get_current_weather
from api.photos_api import get_destination_photos
from api.geocoding_api import geocode
from api.country_api import get_country_info
from components.map_generator import create_trip_map
from components.budget_manager import create_budget_pie, create_daily_cost_bar
from components.weather_display import render_weather_card
from components.itinerary_display import render_itinerary
from components.pdf_generator import generate_pdf
from utils.validators import validate_destination, validate_budget, validate_days
from utils.helpers import format_currency
from streamlit_folium import st_folium

# ─── Page Config ───
st.set_page_config(page_title=APP_NAME, page_icon=APP_ICON, layout="wide", initial_sidebar_state="expanded")

# ─── Load CSS ───
css_path = os.path.join(os.path.dirname(__file__), "..", "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ─── Session State ───
if "itinerary_data" not in st.session_state:
    st.session_state.itinerary_data = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "generated" not in st.session_state:
    st.session_state.generated = False

# ─── Header ───
st.markdown(f"""
<div style="text-align: center; padding: 10px 0 20px 0;">
    <h1 style="font-size: 2.5rem; margin-bottom: 4px;">{APP_ICON} {APP_NAME}</h1>
    <p style="font-size: 1.1rem; color: #a0a8bc;">Your hyper-personalized, budget-optimized, AI-powered travel planner</p>
</div>
""", unsafe_allow_html=True)

# ─── Sidebar ───
with st.sidebar:
    st.markdown(f"## ✈️ Plan Your Trip")

    destination = st.text_input("🌍 Destination", placeholder="e.g., Paris, Goa, Tokyo")

    col1, col2 = st.columns(2)
    with col1:
        days = st.number_input("📅 Days", min_value=1, max_value=30, value=DEFAULT_DAYS)
    with col2:
        budget = st.number_input(f"💰 Budget ({CURRENCY_SYMBOL})", min_value=500, step=1000, value=DEFAULT_BUDGET)

    travel_style = st.selectbox("🎯 Travel Style", TRAVEL_STYLES)
    preferences = st.text_area("📝 Additional Preferences", placeholder="e.g., vegetarian, loves museums, avoid crowds", height=80)

    st.divider()
    generate_btn = st.button("🧞‍♂️ Generate Itinerary", type="primary", use_container_width=True)

    st.divider()
    st.markdown("### 🔥 Popular Destinations")
    # Load popular destinations
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "popular_destinations.json")
    if os.path.exists(data_path):
        with open(data_path) as f:
            pop_dests = json.load(f)
        for d in pop_dests[:5]:
            st.markdown(f"**{d['name']}** — {d['tagline']}  \n*{d['best_for']}* · ~{CURRENCY_SYMBOL}{d['budget_3days_inr']:,}/3 days")

# ─── Main Logic ───
if generate_btn:
    valid_dest, dest_err = validate_destination(destination)
    valid_budget, budget_err = validate_budget(budget)
    valid_days, days_err = validate_days(days)

    if not valid_dest:
        st.error(dest_err)
    elif not valid_budget:
        st.error(budget_err)
    elif not valid_days:
        st.error(days_err)
    else:
        with st.spinner(f"🧞‍♂️ TravelGenie is crafting your perfect {days}-day trip to **{destination}**..."):
            # Get weather
            weather_data = get_current_weather(destination)
            weather_str = weather_data.get("description", "Weather unavailable") if "error" not in weather_data else "Weather unavailable"

            # Generate itinerary
            result = generate_itinerary(
                destination=destination,
                days=days,
                budget=budget,
                preferences=preferences,
                weather_info=weather_str,
                travel_style=travel_style,
            )

            if "error" in result:
                st.error(f"❌ {result['error']}")
            else:
                parsed = result.get("parsed")
                if parsed:
                    st.session_state.itinerary_data = parsed
                    st.session_state.weather_data = weather_data
                    st.session_state.destination = destination
                    st.session_state.generated = True
                    st.toast("✅ Itinerary generated successfully!", icon="🎉")
                else:
                    st.warning("AI returned a non-standard response. Showing raw output:")
                    st.markdown(result.get("raw", "No data"))

# ─── Display Results ───
if st.session_state.generated and st.session_state.itinerary_data:
    data = st.session_state.itinerary_data
    dest = st.session_state.destination

    # Destination hero section
    photos = get_destination_photos(dest, 3)
    hero_cols = st.columns(3)
    for i, col in enumerate(hero_cols):
        if i < len(photos):
            col.image(photos[i], use_container_width=True)

    # Quick stats
    total_cost = data.get("total_estimated_cost", 0)
    num_days = len(data.get("itinerary", []))
    num_activities = sum(len(d.get("activities", [])) for d in data.get("itinerary", []))
    gems = sum(1 for d in data.get("itinerary", []) for a in d.get("activities", []) if a.get("is_hidden_gem"))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💰 Total Cost", format_currency(total_cost))
    m2.metric("📅 Days", num_days)
    m3.metric("🎯 Activities", num_activities)
    m4.metric("💎 Hidden Gems", gems)

    st.markdown("---")

    # Tabs
    tab_itinerary, tab_budget, tab_map, tab_extras, tab_chat, tab_export = st.tabs(
        ["📅 Itinerary", "💰 Budget", "🗺️ Map", "💡 Tips & Extras", "💬 Chat", "📥 Export"]
    )

    # Tab 1: Itinerary
    with tab_itinerary:
        weather_data = st.session_state.get("weather_data", {})
        if weather_data and "error" not in weather_data:
            render_weather_card(weather_data)
        render_itinerary(data)

    # Tab 2: Budget
    with tab_budget:
        budget_breakdown = data.get("budget_breakdown", {})
        if budget_breakdown:
            col_pie, col_bar = st.columns(2)
            with col_pie:
                st.subheader("Budget Allocation")
                fig_pie = create_budget_pie(budget_breakdown)
                st.plotly_chart(fig_pie, use_container_width=True)
            with col_bar:
                st.subheader("Daily Cost Breakdown")
                fig_bar = create_daily_cost_bar(data.get("itinerary", []))
                st.plotly_chart(fig_bar, use_container_width=True)

            st.subheader("Detailed Breakdown")
            breakdown_cols = st.columns(len(budget_breakdown))
            for i, (cat, amt) in enumerate(budget_breakdown.items()):
                breakdown_cols[i].metric(cat.title(), format_currency(amt))
        else:
            st.info("No budget breakdown data available.")

    # Tab 3: Map
    with tab_map:
        locations = []
        for day in data.get("itinerary", []):
            for act in day.get("activities", []):
                coords = act.get("coordinates", {})
                if coords and coords.get("lat") and coords.get("lon"):
                    try:
                        locations.append({
                            "lat": float(coords["lat"]),
                            "lon": float(coords["lon"]),
                            "title": f"Day {day.get('day')}: {act.get('title', '')}",
                            "description": act.get("location", ""),
                            "is_hidden_gem": act.get("is_hidden_gem", False),
                        })
                    except:
                        pass

        if locations:
            trip_map = create_trip_map(locations)
            st_folium(trip_map, height=500, use_container_width=True, returned_objects=[])
        else:
            # Fallback: geocode destination
            geo = geocode(dest)
            if geo["lat"] != 0:
                fallback_map = create_trip_map([{"lat": geo["lat"], "lon": geo["lon"], "title": dest, "description": "Destination center"}])
                st_folium(fallback_map, height=500, use_container_width=True, returned_objects=[])
            else:
                st.warning("No coordinate data available for the map.")

    # Tab 4: Extras
    with tab_extras:
        col_tips, col_pack = st.columns(2)
        with col_tips:
            st.subheader("🏛️ Cultural Tips")
            for tip in data.get("cultural_tips", []):
                st.markdown(f"- {tip}")

            st.subheader("🛡️ Safety Tips")
            for tip in data.get("safety_tips", []):
                st.markdown(f"- {tip}")

        with col_pack:
            st.subheader("🧳 Packing List")
            for item in data.get("packing_list", []):
                st.checkbox(item, key=f"pack_{item}")

            st.subheader("🗣️ Phrase Guide")
            for phrase in data.get("phrase_guide", []):
                st.markdown(f"- **{phrase.get('phrase_english', '')}**: _{phrase.get('phrase_local', '')}_")

    # Tab 5: Chat
    with tab_chat:
        st.subheader("💬 Chat with TravelGenie")
        st.caption("Ask questions or request modifications to your itinerary.")

        # Display chat history
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        user_input = st.chat_input("Ask TravelGenie anything about your trip...")
        if user_input:
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.markdown(user_input)

            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = chat_with_genie(st.session_state.chat_history)
                    st.markdown(response)
                    st.session_state.chat_history.append({"role": "assistant", "content": response})

    # Tab 6: Export
    with tab_export:
        st.subheader("📥 Export Your Itinerary")
        try:
            pdf_bytes = generate_pdf(data)
            st.download_button(
                label="📄 Download PDF",
                data=pdf_bytes,
                file_name=f"TravelGenie_{dest.replace(' ', '_')}_Itinerary.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        except Exception as e:
            st.error(f"PDF generation failed: {e}")

        st.divider()
        st.subheader("📋 Raw JSON Data")
        st.json(data)

# ─── Empty State ───
elif not st.session_state.generated:
    st.markdown("""
    <div style="text-align: center; padding: 60px 20px;">
        <h2 style="color: #4dd0c8 !important;">👈 Enter your trip details in the sidebar to get started!</h2>
        <p style="font-size: 1.1rem; color: #a0a8bc;">TravelGenie will create a personalized itinerary just for you.</p>
    </div>
    """, unsafe_allow_html=True)

    # Show popular destinations
    st.markdown("### 🌟 Explore Popular Destinations")
    data_path = os.path.join(os.path.dirname(__file__), "..", "data", "popular_destinations.json")
    if os.path.exists(data_path):
        with open(data_path) as f:
            pop_dests = json.load(f)
        cols = st.columns(5)
        for i, d in enumerate(pop_dests[:5]):
            with cols[i]:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #0e2a1f, #0e1f3d);
                            padding: 16px; border-radius: 12px; text-align: center;
                            min-height: 140px; border: 1px solid #1a3a2e;
                            box-shadow: 0 2px 8px rgba(0,0,0,0.3);">
                    <h4 style="margin: 0; color: #4dd0c8 !important; font-size: 14px;">{d['name']}</h4>
                    <p style="font-size: 12px; margin: 4px 0; color: #a0a8bc;">{d['tagline']}</p>
                    <p style="font-size: 18px; font-weight: bold; margin: 8px 0; color: #ffb74d;">{CURRENCY_SYMBOL}{d['budget_3days_inr']:,}</p>
                    <p style="font-size: 11px; color: #6b7394;">~3 days</p>
                </div>
                """, unsafe_allow_html=True)
