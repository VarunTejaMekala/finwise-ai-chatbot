"""
modules/data_manager.py
========================
Handles saving, loading, and exporting financial data.
"""

import json
from datetime import datetime


class DataManager:
    """Manages financial data persistence and export."""

    def generate_report(self, data: dict, savings_goal: float | None) -> str:
        """Generate a JSON report of the user's financial data."""
        income = data.get("income", 0)
        expenses = data.get("expenses", {})
        total_exp = sum(expenses.values())
        savings = income - total_exp

        report = {
            "generated_at": datetime.now().isoformat(),
            "summary": {
                "monthly_income": income,
                "total_expenses": total_exp,
                "net_savings": savings,
                "savings_rate_percent": round(savings / income * 100, 2) if income else 0,
                "savings_goal": savings_goal,
                "goal_achieved": savings >= savings_goal if savings_goal else None,
            },
            "expense_breakdown": expenses,
            "annual_projection": {
                "projected_annual_savings": savings * 12,
                "projected_annual_expenses": total_exp * 12,
            }
        }
        return json.dumps(report, indent=2)
