"""
modules/analyzer.py
====================
Pure financial analysis logic — no UI, no API calls.
Calculates insights, alerts, tips, and summaries from raw data.
"""

from dataclasses import dataclass, field


@dataclass
class FinancialAnalyzer:
    data: dict
    savings_goal: float | None = None

    # ── Core Calculations ────────────────────────────────────────────────────
    @property
    def income(self) -> float:
        return self.data.get("income", 0)

    @property
    def expenses(self) -> dict:
        return self.data.get("expenses", {})

    @property
    def total_expenses(self) -> float:
        return sum(self.expenses.values())

    @property
    def savings(self) -> float:
        return self.income - self.total_expenses

    @property
    def savings_rate(self) -> float:
        return (self.savings / self.income * 100) if self.income > 0 else 0

    # ── Spending Ratios ──────────────────────────────────────────────────────
    def spending_ratios(self) -> dict:
        """Return each category's % share of total income."""
        return {
            cat: (amt / self.income * 100) if self.income > 0 else 0
            for cat, amt in self.expenses.items()
        }

    # ── Tips Generator ───────────────────────────────────────────────────────
    def _generate_tips(self) -> list[str]:
        tips = []
        ratios = self.spending_ratios()

        # Rent check (>40% of income)
        rent = ratios.get("Rent/Housing", 0)
        if rent > 40:
            tips.append(f"Your rent is {rent:.0f}% of income — ideally keep it under 30%. "
                        "Consider a roommate or a more affordable area.")

        # Food check (>25%)
        food = ratios.get("Food & Groceries", 0)
        if food > 25:
            food_amt = self.expenses.get("Food & Groceries", 0)
            save_amt = food_amt * 0.25
            tips.append(f"You spend {food:.0f}% of income on food. "
                        f"Meal-prepping and buying in bulk could save you ₹{save_amt:,.0f}/month!")

        # Entertainment check (>15%)
        entertain = ratios.get("Entertainment", 0)
        if entertain > 15:
            ent_amt = self.expenses.get("Entertainment", 0)
            save_amt = ent_amt * 0.3
            tips.append(f"Entertainment is {entertain:.0f}% of income. "
                        f"Cutting back 30% could free up ₹{save_amt:,.0f}/month.")

        # Savings rate tips
        if self.savings_rate >= 20:
            tips.append(f"🌟 Excellent! You're saving {self.savings_rate:.1f}% of your income. "
                        "Keep it up — you're on track for a strong financial future!")
        elif 10 <= self.savings_rate < 20:
            tips.append(f"You're saving {self.savings_rate:.1f}%. Good start! "
                        "Try to push it to 20% by trimming your highest expense category.")
        elif 0 < self.savings_rate < 10:
            tips.append(f"You're saving only {self.savings_rate:.1f}% of income. "
                        "Small cuts across categories can add up quickly!")

        # Savings goal check
        if self.savings_goal and self.savings_goal > 0:
            gap = self.savings_goal - self.savings
            if gap > 0:
                tips.append(f"You need ₹{gap:,.0f} more per month to hit your savings goal. "
                            "Review your top 2 expense categories for cuts.")
            else:
                tips.append(f"🎉 You've exceeded your savings goal by ₹{abs(gap):,.0f}! "
                            "Consider investing the surplus.")

        if not tips:
            tips.append("Your spending looks balanced! Keep tracking every month to stay on top.")

        return tips

    # ── Alert Generator ──────────────────────────────────────────────────────
    def _generate_alert(self) -> str | None:
        if self.savings < 0:
            return (f"Your expenses (₹{self.total_expenses:,}) EXCEED your income "
                    f"(₹{self.income:,}) by ₹{abs(self.savings):,}! "
                    "Immediate action is needed to avoid debt.")
        if self.savings_rate < 5:
            return "Your savings rate is critically low (under 5%). Consider reviewing all expenses."
        return None

    # ── Public API ────────────────────────────────────────────────────────────
    def get_insights(self) -> dict:
        return {
            "income": self.income,
            "total_expenses": self.total_expenses,
            "savings": self.savings,
            "savings_rate": self.savings_rate,
            "tips": self._generate_tips(),
            "alert": self._generate_alert(),
            "spending_ratios": self.spending_ratios(),
        }

    def get_summary_message(self) -> str:
        sign = "+" if self.savings >= 0 else ""
        return (
            f"📊 **Your Financial Summary**\n\n"
            f"- 💵 Income: ₹{self.income:,.0f}\n"
            f"- 💸 Total Expenses: ₹{self.total_expenses:,.0f}\n"
            f"- 🏦 Net Savings: {sign}₹{self.savings:,.0f} ({self.savings_rate:.1f}%)\n\n"
            f"Here are some personalized tips based on your data 👇"
        )
