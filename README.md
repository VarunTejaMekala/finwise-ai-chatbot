# 💰 Financial AI Chatbot
### Smart Money Management for Students & Senior Citizens

---

## 📁 Project Structure

```
financial_ai_chatbot/
│
├── app.py                    ← Main Streamlit application (entry point)
│
├── modules/
│   ├── __init__.py
│   ├── chatbot.py            ← AI chatbot logic (Claude API integration)
│   ├── analyzer.py           ← Financial analysis & tips engine
│   ├── visualizer.py         ← Chart generation (Plotly)
│   └── data_manager.py       ← Data export/import
│
├── assets/
│   └── style.css             ← Custom UI styling
│
├── data/                     ← (Auto-created) Saved reports
│
├── requirements.txt          ← Python dependencies
└── README.md                 ← This file
```

---

## 🎯 Features at a Glance

| Feature | Details |
|---|---|
| 💬 Conversational Chatbot | Guides users step-by-step through income & expense entry |
| 🥧 Pie Chart | Shows expense distribution visually |
| 📊 Bar Chart | Compares spending categories with income line |
| 📈 Savings Forecast | Projects cumulative savings up to 24 months |
| 🤖 AI Advice | Claude AI answers any financial question with personalized context |
| 🎯 Savings Goals | Set a monthly target and track progress |
| ⚠️ Alerts | Warns if expenses exceed income |
| 💾 Export Report | Download financial summary as JSON |
| 👴 Elderly-Friendly UI | Large text, simple language, clear layout |
| 🎓 Student Mode | Relatable tips, student-specific advice |

---

## 🚀 How to Run

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set API Key
```bash
# On Windows
set ANTHROPIC_API_KEY=your_key_here

# On Mac/Linux
export ANTHROPIC_API_KEY=your_key_here
```

### Step 3: Run the App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🔄 How It Works (Flow Diagram)

```
User opens app
      ↓
Select user type (Student / Elderly / Professional)
      ↓
Chatbot greets & asks for monthly income
      ↓
Chatbot collects 7 expense categories one by one
      ↓
Analyzer calculates: savings, savings rate, ratios
      ↓
Dashboard shows: KPI cards + Pie chart + Bar chart + Forecast
      ↓
Chatbot gives AI-powered personalized tips & alerts
      ↓
User can ask any financial question → Claude answers
      ↓
Export report as JSON
```

---

## 💬 Example Chatbot Conversation

```
🤖 Bot:  Hey there! I'm your Financial AI Assistant!
         Let's start with your monthly income...

👤 User: My monthly income is ₹15,000

🤖 Bot:  Great! ₹15,000 noted. Now tell me your Rent/Housing expense.

👤 User: Rent: ₹4,000

🤖 Bot:  Got it! Now, Food & Groceries?

👤 User: Food: ₹3,500

... (continues for all categories) ...

🤖 Bot:  📊 Your Financial Summary:
         - Income: ₹15,000
         - Expenses: ₹12,000  
         - Savings: ₹3,000 (20%)

         💡 You're saving 20% — excellent! Keep it up.
         💡 Food is 23% of income — consider meal prepping.

👤 User: How can I save ₹5,000 per month?

🤖 Bot:  Based on your data, to reach ₹5,000/month savings
         (currently at ₹3,000), you need to cut ₹2,000 more.
         Your biggest opportunity is Food (₹3,500) — reducing
         it by ₹1,500 through home cooking, and Entertainment
         (₹1,200) by ₹500 would get you there!
```

---

## 📊 Charts Generated

1. **Pie Chart** — Donut-style chart showing % split of each expense category
2. **Bar Chart** — Vertical bars per category with income baseline + red highlight for overspending
3. **Forecast Chart** — Line chart projecting cumulative savings over 3–24 months

---

## 🧠 AI Integration

- **Model**: Claude (Anthropic)
- **API**: `anthropic` Python SDK
- **System Prompt**: Includes full user financial data for context-aware answers
- **Tone Adaptation**: Adjusts language complexity based on user type (student/elderly/professional)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend/UI | Streamlit |
| AI / NLP | Anthropic Claude API |
| Charts | Plotly |
| Data Processing | Python (native) |
| Styling | Custom CSS |
| Export | JSON |

---

## 👥 Target Users

### 🎓 Students
- Limited income (stipend/pocket money)
- Needs budgeting guidance
- Tips: student discounts, cooking at home, free resources

### 👴 Senior Citizens
- Pension/fixed income
- Simple, clear language
- Large readable text, no jargon
- Patient, warm chatbot tone

---

## 📌 Key Design Decisions

1. **Split layout** (Chat | Dashboard) — users can chat and see charts simultaneously
2. **Stage-based flow** — prevents overwhelming users with all inputs at once
3. **Color-coded alerts** — red for overspending, green for good habits
4. **Transparent backgrounds** — clean, modern look compatible with Streamlit themes
5. **Accessible fonts** — Plus Jakarta Sans for readability at large sizes

---

*Built with ❤️ using Python, Streamlit, Plotly & Anthropic Claude*
