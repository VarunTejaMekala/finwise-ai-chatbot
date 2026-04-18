"""
modules/chatbot.py
==================
Handles all chatbot logic — welcome messages, Q&A, and financial advice generation.
Integrates with Anthropic Claude API for intelligent, context-aware responses.
"""

import anthropic
import json


class FinancialChatbot:
    """AI-powered financial chatbot using Claude."""

    def __init__(self):
        self.client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
        self.model = "claude-opus-4-5"

    # ── Welcome Message ──────────────────────────────────────────────────────
    def get_welcome_message(self, user_type: str) -> str:
        """Return a personalized welcome message."""
        if "Senior" in user_type or "Elderly" in user_type:
            return (
                "🙏 Welcome! I'm your friendly Financial Assistant.\n\n"
                "I'm here to help you understand your monthly money — simply and clearly. "
                "Don't worry about any complicated terms. I'll guide you step by step.\n\n"
                "**Let's start!** 😊 Could you please tell me your **monthly income** (pension, "
                "rent income, family support — anything you receive each month)?"
            )
        elif "Student" in user_type:
            return (
                "👋 Hey there! Welcome to your Financial AI Assistant!\n\n"
                "I'll help you budget smarter, track your spending, and save more — "
                "even on a student budget! 💪\n\n"
                "**Let's kick things off!** What is your **monthly income**? "
                "(Include stipend, part-time earnings, pocket money — all of it!)"
            )
        else:
            return (
                "💼 Welcome to your Personal Financial AI Assistant!\n\n"
                "I'll analyze your income and expenses to give you actionable insights "
                "and help you build a stronger financial future. 🚀\n\n"
                "**Let's begin!** Please enter your **monthly income** to get started."
            )

    # ── Free-form Q&A ────────────────────────────────────────────────────────
    def answer_question(self, question: str, financial_data: dict,
                        savings_goal: float | None, user_type: str) -> str:
        """Use Claude to answer a user financial question with full context."""

        income = financial_data.get("income", 0)
        expenses = financial_data.get("expenses", {})
        total_exp = sum(expenses.values())
        savings = income - total_exp

        # Adjust tone based on user type
        tone_instruction = ""
        if "Senior" in user_type or "Elderly" in user_type:
            tone_instruction = ("Use very simple language. Avoid financial jargon. "
                                "Be warm, patient, and encouraging. Use short sentences.")
        elif "Student" in user_type:
            tone_instruction = ("Be relatable, friendly, and motivating. "
                                "Mention student-specific tips like cooking at home, "
                                "student discounts, and free resources.")

        system_prompt = f"""You are a friendly, expert financial advisor AI assistant embedded in 
a personal finance app. {tone_instruction}

USER FINANCIAL DATA:
- Monthly Income: ₹{income:,}
- Total Expenses: ₹{total_exp:,}
- Net Savings: ₹{savings:,}
- Savings Goal: ₹{savings_goal:,} per month (if set, else None)
- Expense Breakdown: {json.dumps(expenses, indent=2)}

RULES:
1. Keep responses concise (3-5 sentences max).
2. Always use ₹ (Indian Rupee) as the currency.
3. Reference the user's actual numbers when giving advice.
4. Be actionable — give specific, practical suggestions.
5. Encourage positive financial habits.
6. If expenses exceed income, gently but clearly flag this.
"""

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=400,
                system=system_prompt,
                messages=[{"role": "user", "content": question}]
            )
            return response.content[0].text
        except Exception as e:
            return (f"I'm having trouble connecting right now, but here's a quick tip: "
                    f"Your savings rate is {savings/income*100:.1f}% — "
                    f"financial experts recommend saving at least 20% of your income!")
