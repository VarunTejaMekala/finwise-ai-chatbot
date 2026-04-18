"""
💰 Financial AI Chatbot
========================
Main application entry point using Streamlit.
Run with: streamlit run app.py
"""

import streamlit as st
from modules.chatbot import FinancialChatbot
from modules.visualizer import FinancialVisualizer
from modules.analyzer import FinancialAnalyzer
from modules.data_manager import DataManager
import json
from datetime import datetime

# ── Page Configuration ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="💰 Financial AI Assistant",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Custom CSS ────────────────────────────────────────────────────────────
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ── Session State Initialization ───────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "financial_data" not in st.session_state:
    st.session_state.financial_data = {}
if "stage" not in st.session_state:
    st.session_state.stage = "welcome"          # welcome → income → expenses → analysis
if "expense_index" not in st.session_state:
    st.session_state.expense_index = 0
if "chatbot" not in st.session_state:
    st.session_state.chatbot = FinancialChatbot()
if "savings_goal" not in st.session_state:
    st.session_state.savings_goal = None

EXPENSE_CATEGORIES = ["Rent/Housing", "Food & Groceries", "Electricity & Bills",
                      "Transportation", "Entertainment", "Medical/Health", "Others"]

# ── Helpers ───────────────────────────────────────────────────────────────────
def add_message(role: str, content: str):
    st.session_state.messages.append({
        "role": role,
        "content": content,
        "time": datetime.now().strftime("%H:%M")
    })

def bot_say(text: str):
    add_message("assistant", text)

def user_say(text: str):
    add_message("user", text)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💰 Financial AI Assistant")
    st.markdown("---")

    # User type selector
    st.markdown("### 👤 Who are you?")
    user_type = st.radio("", ["🎓 Student", "👴 Senior / Elderly", "💼 Working Professional"],
                         key="user_type")

    st.markdown("---")

    # Savings goal
    st.markdown("### 🎯 Set Savings Goal")
    goal_amount = st.number_input("Monthly savings target (₹)", min_value=0, step=500, value=0)
    if st.button("Set Goal"):
        st.session_state.savings_goal = goal_amount
        st.success(f"Goal set: ₹{goal_amount:,}/month")

    st.markdown("---")

    # Reset button
    if st.button("🔄 Start Over"):
        for key in ["messages", "financial_data", "stage", "expense_index", "savings_goal"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

    st.markdown("---")
    st.caption("📌 Built for Students & Senior Citizens")
    st.caption("🔒 Your data stays private")

# ── Main Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class='main-header'>
    <h1>💰 Financial AI Assistant</h1>
    <p>Your personal money manager — smart, simple, and friendly</p>
</div>
""", unsafe_allow_html=True)

# ── Layout: Chat | Dashboard ──────────────────────────────────────────────────
col_chat, col_dash = st.columns([1, 1], gap="large")

# ══════════════════════════════════════════════════════════════════════════════
# LEFT COLUMN — Conversational Chatbot
# ══════════════════════════════════════════════════════════════════════════════
with col_chat:
    st.markdown("### 💬 Chat with your Financial Advisor")

    # Welcome message (only once)
    if st.session_state.stage == "welcome" and not st.session_state.messages:
        user_label = user_type.split(" ", 1)[1]
        welcome = st.session_state.chatbot.get_welcome_message(user_label)
        bot_say(welcome)
        st.session_state.stage = "income"

    # ── Render chat history ─────────────────────────────────────────────────
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "assistant":
                st.markdown(f"""
                <div class='chat-bubble bot-bubble'>
                    <span class='bubble-icon'>🤖</span>
                    <div class='bubble-text'>{msg['content']}</div>
                    <span class='bubble-time'>{msg['time']}</span>
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='chat-bubble user-bubble'>
                    <span class='bubble-icon'>👤</span>
                    <div class='bubble-text'>{msg['content']}</div>
                    <span class='bubble-time'>{msg['time']}</span>
                </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Input Stage: Income ─────────────────────────────────────────────────
    if st.session_state.stage == "income":
        with st.form("income_form", clear_on_submit=True):
            income_val = st.number_input("Enter your monthly income (₹)", min_value=0, step=500)
            submitted = st.form_submit_button("✅ Submit Income")
            if submitted and income_val > 0:
                user_say(f"My monthly income is ₹{income_val:,}")
                st.session_state.financial_data["income"] = income_val
                st.session_state.financial_data["expenses"] = {}
                st.session_state.stage = "expenses"
                st.session_state.expense_index = 0
                bot_say(f"Great! ₹{income_val:,} noted. 📝 Now let's track your expenses one by one. "
                        f"Please enter how much you spend on **{EXPENSE_CATEGORIES[0]}** per month.")
                st.rerun()

    # ── Input Stage: Expenses ───────────────────────────────────────────────
    elif st.session_state.stage == "expenses":
        idx = st.session_state.expense_index
        if idx < len(EXPENSE_CATEGORIES):
            cat = EXPENSE_CATEGORIES[idx]
            with st.form(f"expense_form_{idx}", clear_on_submit=True):
                expense_val = st.number_input(f"₹ spent on {cat}", min_value=0, step=100)
                submitted = st.form_submit_button(f"✅ Submit {cat}")
                if submitted:
                    user_say(f"{cat}: ₹{expense_val:,}")
                    st.session_state.financial_data["expenses"][cat] = expense_val
                    st.session_state.expense_index += 1
                    next_idx = st.session_state.expense_index
                    if next_idx < len(EXPENSE_CATEGORIES):
                        bot_say(f"Got it! Now, how much do you spend on "
                                f"**{EXPENSE_CATEGORIES[next_idx]}**?")
                    else:
                        st.session_state.stage = "analysis"
                        bot_say("✅ All expenses collected! Analyzing your finances now... 📊")
                    st.rerun()

    # ── Input Stage: Analysis & Advice ─────────────────────────────────────
    elif st.session_state.stage == "analysis":
        data = st.session_state.financial_data
        analyzer = FinancialAnalyzer(data, st.session_state.savings_goal)
        insights = analyzer.get_insights()

        # Only show analysis message once
        if not any("📊 **Your Financial Summary**" in m["content"]
                   for m in st.session_state.messages):
            summary = analyzer.get_summary_message()
            bot_say(summary)
            for tip in insights["tips"]:
                bot_say(f"💡 {tip}")
            if insights["alert"]:
                bot_say(f"⚠️ **ALERT:** {insights['alert']}")
            st.rerun()

        # Free-form Q&A
        st.markdown("#### ❓ Ask me anything about your finances")
        with st.form("qa_form", clear_on_submit=True):
            user_q = st.text_input("Type your question here...",
                                   placeholder="e.g. How can I save more money?")
            asked = st.form_submit_button("Send 📨")
            if asked and user_q.strip():
                user_say(user_q)
                answer = st.session_state.chatbot.answer_question(
                    user_q, st.session_state.financial_data,
                    st.session_state.savings_goal, user_type)
                bot_say(answer)
                st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# RIGHT COLUMN — Dashboard & Visualizations
# ══════════════════════════════════════════════════════════════════════════════
with col_dash:
    st.markdown("### 📊 Financial Dashboard")

    if st.session_state.stage == "analysis" and st.session_state.financial_data.get("expenses"):
        data = st.session_state.financial_data
        analyzer = FinancialAnalyzer(data, st.session_state.savings_goal)
        visualizer = FinancialVisualizer(data)

        # ── KPI Cards ──────────────────────────────────────────────────────
        income = data["income"]
        total_exp = sum(data["expenses"].values())
        savings = income - total_exp
        savings_pct = (savings / income * 100) if income > 0 else 0
        savings_color = "#22c55e" if savings >= 0 else "#ef4444"

        st.markdown(f"""
        <div class='kpi-grid'>
            <div class='kpi-card income'>
                <div class='kpi-label'>💵 Monthly Income</div>
                <div class='kpi-value'>₹{income:,.0f}</div>
            </div>
            <div class='kpi-card expense'>
                <div class='kpi-label'>💸 Total Expenses</div>
                <div class='kpi-value'>₹{total_exp:,.0f}</div>
            </div>
            <div class='kpi-card savings' style='border-color:{savings_color}'>
                <div class='kpi-label'>🏦 Net Savings</div>
                <div class='kpi-value' style='color:{savings_color}'>₹{savings:,.0f}</div>
                <div class='kpi-sub'>{savings_pct:.1f}% of income</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Savings goal progress
        if st.session_state.savings_goal and st.session_state.savings_goal > 0:
            goal = st.session_state.savings_goal
            progress = min(max(savings / goal, 0), 1)
            st.markdown(f"**🎯 Savings Goal Progress:** ₹{savings:,.0f} / ₹{goal:,.0f}")
            st.progress(progress)

        st.markdown("---")

        # ── Charts ─────────────────────────────────────────────────────────
        tab1, tab2, tab3 = st.tabs(["🥧 Pie Chart", "📊 Bar Chart", "📈 Future Forecast"])

        with tab1:
            fig_pie = visualizer.pie_chart()
            st.plotly_chart(fig_pie, use_container_width=True)

        with tab2:
            fig_bar = visualizer.bar_chart()
            st.plotly_chart(fig_bar, use_container_width=True)

        with tab3:
            months = st.slider("Forecast months", 3, 24, 12)
            fig_forecast = visualizer.forecast_chart(months)
            st.plotly_chart(fig_forecast, use_container_width=True)

        # ── Export ──────────────────────────────────────────────────────────
        st.markdown("---")
        st.markdown("#### 💾 Export Your Report")
        dm = DataManager()
        report_json = dm.generate_report(data, st.session_state.savings_goal)
        st.download_button(
            "📥 Download Report (JSON)",
            data=report_json,
            file_name=f"financial_report_{datetime.now().strftime('%Y%m%d')}.json",
            mime="application/json"
        )

    else:
        st.markdown("""
        <div class='empty-dashboard'>
            <div class='empty-icon'>📊</div>
            <h3>Your dashboard will appear here</h3>
            <p>Complete the chat on the left to see your financial analysis, charts, and personalized advice.</p>
        </div>
        """, unsafe_allow_html=True)
