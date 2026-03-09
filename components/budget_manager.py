import plotly.express as px
import plotly.graph_objects as go


DARK_TEMPLATE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#e8eaf0", family="Inter"),
)


def create_budget_pie(budget_breakdown: dict) -> go.Figure:
    """Create a donut chart for budget breakdown in ₹ (dark theme)."""
    labels = [k.title() for k in budget_breakdown.keys()]
    values = list(budget_breakdown.values())

    colors = ["#26a69a", "#00796b", "#4dd0c8", "#004d40", "#80cbc4", "#00897b"]

    fig = px.pie(
        names=labels,
        values=values,
        hole=0.45,
        color_discrete_sequence=colors,
    )
    fig.update_traces(
        textposition="inside",
        textinfo="label+percent",
        textfont=dict(color="white", size=12),
        hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>%{percent}<extra></extra>",
        marker=dict(line=dict(color="#0e1117", width=2)),
    )
    fig.update_layout(
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=-0.2, font=dict(color="#a0a8bc")),
        margin=dict(t=30, b=30, l=10, r=10),
        height=350,
        **DARK_TEMPLATE,
    )
    return fig


def create_daily_cost_bar(itinerary: list) -> go.Figure:
    """Create a bar chart showing daily costs (dark theme)."""
    days, costs = [], []
    for day in itinerary:
        day_num = day.get("day", 0)
        total = sum(act.get("cost", 0) for act in day.get("activities", []))
        days.append(f"Day {day_num}")
        costs.append(total)

    fig = go.Figure(
        go.Bar(
            x=days,
            y=costs,
            marker_color="#26a69a",
            marker_line=dict(color="#4dd0c8", width=1),
            text=[f"₹{c:,.0f}" for c in costs],
            textposition="outside",
            textfont=dict(color="#4dd0c8", size=13),
        )
    )
    fig.update_layout(
        xaxis=dict(title="Day", color="#a0a8bc", gridcolor="#2d3548"),
        yaxis=dict(title="Cost (₹)", color="#a0a8bc", gridcolor="#2d3548"),
        height=300,
        margin=dict(t=30, b=30),
        **DARK_TEMPLATE,
    )
    return fig
