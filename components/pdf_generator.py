from fpdf import FPDF
import io


def generate_pdf(itinerary_data: dict) -> bytes:
    """Generate a PDF of the itinerary."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Title
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 15, f"TravelGenie AI - Trip to {itinerary_data.get('destination', '')}", ln=True, align="C")
    pdf.ln(5)

    # Budget
    pdf.set_font("Helvetica", "B", 12)
    total = itinerary_data.get("total_estimated_cost", 0)
    pdf.cell(0, 8, f"Total Estimated Cost: Rs. {total:,.0f}", ln=True)
    pdf.ln(3)

    # Budget Breakdown
    breakdown = itinerary_data.get("budget_breakdown", {})
    if breakdown:
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(0, 8, "Budget Breakdown:", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for category, amount in breakdown.items():
            pdf.cell(0, 7, f"  - {category.title()}: Rs. {amount:,.0f}", ln=True)
        pdf.ln(3)

    # Itinerary
    for day in itinerary_data.get("itinerary", []):
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(0, 10, f"Day {day.get('day', '')}: {day.get('date_or_label', '')}", ln=True)
        if day.get("theme"):
            pdf.set_font("Helvetica", "I", 10)
            pdf.cell(0, 6, f"Theme: {day['theme']}", ln=True)

        for act in day.get("activities", []):
            pdf.set_font("Helvetica", "B", 10)
            cost_str = "Free" if act.get("is_free") else f"Rs. {act.get('cost', 0):,.0f}"
            gem = " [Hidden Gem]" if act.get("is_hidden_gem") else ""
            pdf.cell(0, 7, f"  {act.get('time', '')} - {act.get('title', '')}{gem} ({cost_str})", ln=True)
            pdf.set_font("Helvetica", "", 9)
            pdf.cell(0, 6, f"    Location: {act.get('location', '')}", ln=True)
            desc = act.get("description", "")
            if desc:
                pdf.multi_cell(0, 5, f"    {desc}")
            if act.get("backup_plan"):
                pdf.set_font("Helvetica", "I", 9)
                pdf.cell(0, 5, f"    Backup: {act['backup_plan']}", ln=True)
        pdf.ln(3)

    # Cultural Tips
    tips = itinerary_data.get("cultural_tips", [])
    if tips:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, "Cultural Tips:", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for tip in tips:
            pdf.multi_cell(0, 6, f"  - {tip}")
        pdf.ln(3)

    # Packing List
    packing = itinerary_data.get("packing_list", [])
    if packing:
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 10, "Packing List:", ln=True)
        pdf.set_font("Helvetica", "", 10)
        for item in packing:
            pdf.cell(0, 6, f"  - {item}", ln=True)

    return bytes(pdf.output())
