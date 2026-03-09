def format_itinerary_markdown(itinerary_data: dict) -> str:
    """Convert itinerary JSON to readable markdown."""
    lines = []
    dest = itinerary_data.get("destination", "")
    total = itinerary_data.get("total_estimated_cost", 0)
    lines.append(f"# 🧞‍♂️ Trip to {dest}")
    lines.append(f"**Total Estimated Cost:** ₹{total:,.0f}")
    lines.append("")

    for day in itinerary_data.get("itinerary", []):
        lines.append(f"## Day {day.get('day', '?')}: {day.get('date_or_label', '')}")
        if day.get("theme"):
            lines.append(f"*Theme: {day['theme']}*")
        lines.append("")
        for act in day.get("activities", []):
            cost = "Free" if act.get("is_free") else f"₹{act.get('cost', 0):,.0f}"
            gem = " 💎" if act.get("is_hidden_gem") else ""
            lines.append(f"- **{act.get('time', '')}** | {act.get('title', '')}{gem} — {cost}")
            lines.append(f"  📍 {act.get('location', '')}")
            lines.append(f"  {act.get('description', '')}")
            lines.append("")

    return "\n".join(lines)
