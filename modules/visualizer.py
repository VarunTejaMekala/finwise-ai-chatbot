"""
modules/visualizer.py
======================
All chart/graph generation using Plotly.
Produces: Pie chart, Bar chart, Forecast line chart.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta


# Warm, accessible color palette (works for elderly users too)
COLORS = [
    "#F97316",  # orange
    "#3B82F6",  # blue
    "#22C55E",  # green
    "#A855F7",  # purple
    "#EF4444",  # red
    "#F59E0B",  # amber
    "#14B8A6",  # teal
]

CHART_FONT = dict(family="Segoe UI, Arial", size=14, color="#1e293b")
BG_COLOR = "rgba(0,0,0,0)"   # transparent


class FinancialVisualizer:
    """Generates Plotly charts from financial data."""

    def __init__(self, data: dict):
        self.income = data.get("income", 0)
        self.expenses = data.get("expenses", {})
        # Filter out zero-value categories
        self.active_expenses = {k: v for k, v in self.expenses.items() if v > 0}

    # ── Pie Chart ────────────────────────────────────────────────────────────
    def pie_chart(self) -> go.Figure:
        labels = list(self.active_expenses.keys())
        values = list(self.active_expenses.values())

        fig = go.Figure(go.Pie(
            labels=labels,
            values=values,
            hole=0.45,
            marker=dict(colors=COLORS[:len(labels)],
                        line=dict(color="white", width=2)),
            textinfo="label+percent",
            textfont=dict(size=13),
            hovertemplate="<b>%{label}</b><br>₹%{value:,.0f}<br>%{percent}<extra></extra>",
        ))

        # Center annotation
        fig.add_annotation(
            text=f"₹{sum(values):,.0f}<br><span style='font-size:11px'>Total Expenses</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=16, color="#1e293b"),
            align="center"
        )

        fig.update_layout(
            title=dict(text="💸 Expense Distribution", font=dict(size=18), x=0.02),
            showlegend=True,
            legend=dict(orientation="v", x=1.02, y=0.5, font=dict(size=12)),
            margin=dict(l=10, r=10, t=50, b=10),
            paper_bgcolor=BG_COLOR,
            plot_bgcolor=BG_COLOR,
            font=CHART_FONT,
        )
        return fig

    # ── Bar Chart ─────────────────────────────────────────────────────────────
    def bar_chart(self) -> go.Figure:
        categories = list(self.active_expenses.keys())
        amounts = list(self.active_expenses.values())

        # Color bars: red if > 30% of income, green otherwise
        bar_colors = [
            "#EF4444" if (amt / self.income * 100 > 30) else COLORS[i % len(COLORS)]
            for i, amt in enumerate(amounts)
        ]

        fig = go.Figure()

        # Income baseline
        fig.add_hline(
            y=self.income, line_dash="dash", line_color="#64748b", line_width=1.5,
            annotation_text=f"Income ₹{self.income:,}", annotation_position="top right",
            annotation_font=dict(size=12, color="#64748b")
        )

        fig.add_trace(go.Bar(
            x=categories,
            y=amounts,
            marker_color=bar_colors,
            marker_line=dict(color="white", width=1.5),
            text=[f"₹{v:,.0f}" for v in amounts],
            textposition="outside",
            textfont=dict(size=12),
            hovertemplate="<b>%{x}</b><br>₹%{y:,.0f}<extra></extra>",
        ))

        fig.update_layout(
            title=dict(text="📊 Category-wise Spending", font=dict(size=18), x=0.02),
            xaxis=dict(title="", tickangle=-20, tickfont=dict(size=12)),
            yaxis=dict(title="Amount (₹)", tickprefix="₹", tickfont=dict(size=12)),
            margin=dict(l=10, r=10, t=60, b=60),
            paper_bgcolor=BG_COLOR,
            plot_bgcolor="#f8fafc",
            font=CHART_FONT,
            showlegend=False,
        )
        return fig

    # ── Forecast Chart ───────────────────────────────────────────────────────
    def forecast_chart(self, months: int = 12) -> go.Figure:
        """Project cumulative savings over N months."""
        monthly_savings = self.income - sum(self.expenses.values())

        today = datetime.today()
        dates = [today + timedelta(days=30 * i) for i in range(months + 1)]
        cumulative = [max(monthly_savings * i, 0) for i in range(months + 1)]

        fig = go.Figure()

        # Shaded area
        fig.add_trace(go.Scatter(
            x=dates, y=cumulative,
            fill="tozeroy",
            fillcolor="rgba(34,197,94,0.15)",
            line=dict(color="#22C55E", width=2.5),
            mode="lines+markers",
            marker=dict(size=7, color="#22C55E"),
            name="Projected Savings",
            hovertemplate="%{x|%b %Y}<br>₹%{y:,.0f}<extra></extra>",
        ))

        # Milestone annotations at 3, 6, 12 months
        for m in [3, 6, 12]:
            if m <= months:
                amt = monthly_savings * m
                if amt > 0:
                    fig.add_annotation(
                        x=dates[m], y=amt,
                        text=f"₹{amt:,.0f}",
                        showarrow=True, arrowhead=2, arrowcolor="#22C55E",
                        font=dict(size=11, color="#15803d"),
                        bgcolor="rgba(255,255,255,0.8)",
                        bordercolor="#22C55E", borderwidth=1,
                    )

        fig.update_layout(
            title=dict(text=f"📈 Savings Forecast — Next {months} Months", font=dict(size=18), x=0.02),
            xaxis=dict(title="Month", tickformat="%b %Y", tickfont=dict(size=11)),
            yaxis=dict(title="Cumulative Savings (₹)", tickprefix="₹", tickfont=dict(size=12)),
            margin=dict(l=10, r=10, t=60, b=40),
            paper_bgcolor=BG_COLOR,
            plot_bgcolor="#f8fafc",
            font=CHART_FONT,
            showlegend=False,
        )

        if monthly_savings <= 0:
            fig.add_annotation(
                text="⚠️ No savings to forecast — expenses exceed income",
                xref="paper", yref="paper", x=0.5, y=0.5,
                showarrow=False, font=dict(size=16, color="#ef4444"),
                bgcolor="rgba(255,255,255,0.9)",
            )

        return fig
