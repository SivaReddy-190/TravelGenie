import streamlit as st


def render_weather_card(weather: dict):
    """Render a styled weather card with dark theme."""
    if "error" in weather:
        st.warning(f"Weather unavailable: {weather['error']}")
        return

    icon_url = f"http://openweathermap.org/img/wn/{weather.get('icon', '01d')}@2x.png"

    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #0a1628 0%, #1a237e 40%, #0277bd 100%);
                border-radius: 16px; padding: 22px; color: white; margin-bottom: 16px;
                border: 1px solid #1a3a6e; box-shadow: 0 4px 16px rgba(0,0,0,0.3);">
        <div style="display: flex; align-items: center; gap: 14px;">
            <img src="{icon_url}" width="68" style="filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));" />
            <div>
                <h3 style="margin:0; color: #4dd0c8 !important; font-size: 22px;">{weather.get('city', '')}</h3>
                <p style="margin:2px 0 0 0; font-size: 15px; color: #b0c4de !important;">{weather.get('description', '')}</p>
            </div>
            <div style="margin-left: auto; text-align: right;">
                <span style="font-size: 40px; font-weight: 700; color: #ffffff !important;">{weather.get('temp', '--')}°C</span>
            </div>
        </div>
        <div style="display: flex; gap: 24px; margin-top: 14px; font-size: 13px; color: #8eafc8 !important;">
            <span>🌡 Feels like {weather.get('feels_like', '--')}°C</span>
            <span>💧 Humidity {weather.get('humidity', '--')}%</span>
            <span>💨 Wind {weather.get('wind_speed', '--')} m/s</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
