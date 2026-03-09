import streamlit as st


def render_itinerary(itinerary_data: dict):
    """Render the full itinerary with dark-themed styled cards using st.markdown."""

    for day in itinerary_data.get("itinerary", []):
        day_num = day.get("day", "?")
        label = day.get("date_or_label", "")
        theme = day.get("theme", "")

        # Remove redundant "Day X:" prefix from label if AI already included it
        label_clean = label
        if label.lower().startswith(f"day {day_num}"):
            label_clean = label[len(f"day {day_num}"):].lstrip(":").strip()

        # Day header - gradient banner
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #00796b, #26a69a);
                    padding: 14px 22px; border-radius: 12px; margin: 18px 0 10px 0;">
            <h3 style="margin:0; color:white !important; font-size: 20px;">📅 Day {day_num}: {label_clean}</h3>
            {"<p style='margin:4px 0 0 0; opacity:0.85; font-size:14px; color:#e0f2f1 !important;'>🎯 " + theme + "</p>" if theme else ""}
        </div>
        """, unsafe_allow_html=True)

        for act in day.get("activities", []):
            gem_badge = "💎 " if act.get("is_hidden_gem") else ""
            free_badge = "🆓 " if act.get("is_free") else ""
            weather_badge = "🌤️ " if act.get("weather_dependent") else ""
            cost_str = "Free" if act.get("is_free") else f"₹{act.get('cost', 0):,.0f}"
            backup_html = f'<p style="color:#ffb74d !important;font-size:13px;margin:6px 0 0 0;">☔ Backup: {act.get("backup_plan", "")}</p>' if act.get('backup_plan') else ""

            st.markdown(f"""
            <div style="background:#1a1f2e !important; border-left:4px solid #26a69a; padding:14px 18px;
                        margin:8px 0; border-radius:0 10px 10px 0;
                        box-shadow: 0 2px 8px rgba(0,0,0,0.3); border: 1px solid #2d3548; border-left: 4px solid #26a69a;">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span style="font-weight:600; color:#4dd0c8 !important; font-size:15px;">🕐 {act.get('time', '')}</span>
                    <span style="background:#0e2a1f; color:#4dd0c8 !important; padding:3px 14px; border-radius:14px;
                                 font-size:13px; font-weight:600; border: 1px solid #1a3a2e;">{cost_str}</span>
                </div>
                <h4 style="margin:8px 0 4px 0; color:#e8eaf0 !important; font-size:16px; font-weight:600;">
                    {gem_badge}{free_badge}{weather_badge}{act.get('title', '')}</h4>
                <p style="color:#a0a8bc !important; font-size:14px; margin:2px 0;">📍 {act.get('location', '')}</p>
                <p style="color:#c8cdd8 !important; font-size:14px; margin:4px 0 0 0; line-height:1.5;">
                    {act.get('description', '')}</p>
                {backup_html}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<hr style='border: none; border-top: 1px dashed #2d3548; margin: 4px 0 12px 0;'>", unsafe_allow_html=True)
