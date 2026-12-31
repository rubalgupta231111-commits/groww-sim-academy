import json
import os
import random
import time
from datetime import datetime

import pandas as pd
import streamlit as st


# ============================================================
# GROWWSIM ACADEMY
# Educational virtual-market learning game
# ============================================================

st.set_page_config(
    page_title="GrowwSim Academy",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DATA_FILE = "growwsim_player.json"
STARTING_BALANCE = 10_000
PASS_MARK = 70
APP_VERSION = "3.0"


# ============================================================
# DESIGN
# ============================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(circle at 8% 5%, #173b66 0%, transparent 27%),
        radial-gradient(circle at 95% 12%, #35205f 0%, transparent 25%),
        radial-gradient(circle at 70% 95%, #073d46 0%, transparent 30%),
        linear-gradient(135deg, #07111f 0%, #0b1728 50%, #101a30 100%);
    color: #edf4ff;
}

/* Main content */
.block-container {
    max-width: 1350px;
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d31, #0a1423);
    border-right: 1px solid #243751;
}

section[data-testid="stSidebar"] * {
    color: #e8f0ff;
}

/* Text */
h1, h2, h3, h4 {
    color: #f3f7ff !important;
    font-weight: 750 !important;
}

p, label, li {
    color: #c4d1e3;
}

small {
    color: #9eafc7 !important;
}

/* Hero section */
.hero {
    padding: 30px;
    border-radius: 24px;
    background:
        radial-gradient(circle at 85% 20%, #3476a855, transparent 35%),
        linear-gradient(120deg, #142b4a, #1c2850 55%, #24305b);
    border: 1px solid #49618a;
    box-shadow: 0 15px 45px #00000035;
    margin-bottom: 24px;
}

.hero-title {
    font-size: 34px;
    font-weight: 850;
    color: #ffffff;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #c5d7f2;
    font-size: 15px;
}

/* Cards */
div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #182a43, #132239);
    border: 1px solid #2b4566;
    border-radius: 17px;
    padding: 18px 20px;
    box-shadow: 0 8px 25px #00000020;
}

div[data-testid="stMetricLabel"] {
    color: #a9bdd8 !important;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-weight: 800;
}

/* Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(145deg, #14243a, #101d30);
    border: 1px solid #2b405e;
    border-radius: 18px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(110deg, #2879e8, #6855db);
    color: white !important;
    border: 0;
    border-radius: 11px;
    min-height: 42px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #3991ff, #806bff);
    border: 1px solid #a4baff;
    transform: translateY(-2px);
    box-shadow: 0 7px 20px #3979e855;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background: #14243a !important;
    color: #ffffff !important;
    border: 1px solid #38516f !important;
    border-radius: 10px !important;
}

/* Radio and checkbox */
.stRadio label,
.stCheckbox label {
    color: #dce7f7 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #111f33;
    padding: 7px;
    border-radius: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #b9c9df;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    background: #28558b !important;
    color: white !important;
}

/* Progress */
.stProgress > div > div > div > div {
    background: linear-gradient(90deg, #20c9a6, #398cff, #8b6cff);
}

/* Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #304763;
    border-radius: 13px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #2a3d57;
}

/* Custom cards */
.info-card {
    background: linear-gradient(135deg, #172c46, #17233d);
    border: 1px solid #304d70;
    padding: 19px;
    border-radius: 17px;
    margin: 8px 0;
}

.level-card {
    background: linear-gradient(135deg, #182c45, #17233c);
    border: 1px solid #304b6d;
    border-radius: 15px;
    padding: 15px;
    min-height: 145px;
}

.section-label {
    color: #69b7ff;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.success-card {
    background: linear-gradient(135deg, #103c3c, #123b31);
    border: 1px solid #237c69;
    border-radius: 15px;
    padding: 18px;
}

.locked-card {
    opacity: 0.55;
}

.badge-card {
    background: linear-gradient(135deg, #25395d, #382c60);
    border: 1px solid #655a9e;
    border-radius: 15px;
    padding: 18px;
    text-align: center;
}

.muted {
    color: #9eb0c8;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# 50-LEVEL CURRICULUM
# ============================================================

CURRICULUM = [
    ("Financial Foundations", [
        ("What is money and investing?",
         "Money is used to exchange goods and services. Investing means committing resources to an asset that may gain or lose value.",
         "Identify the difference between saving and investing.",
         "Which statement best describes investing?",
         ["A guaranteed way to get rich",
          "Putting resources into an asset that may rise or fall",
          "A way to avoid all risk",
          "Borrowing to buy things"], 1),

        ("Saving vs investing",
         "Savings are generally kept accessible. Investments can fluctuate in value and are usually considered with a longer time horizon.",
         "Match a financial goal to an appropriate time horizon.",
         "What is generally more suitable for money needed next month?",
         ["A volatile share",
          "A leveraged trade",
          "A readily accessible savings option",
          "A speculative asset"], 2),

        ("What is the stock market?",
         "A stock market is an organised marketplace where eligible securities can be issued and traded. A share represents ownership in a company.",
         "Explain what a share represents.",
         "Owning one share generally means owning:",
         ["A small ownership interest in a company",
          "A guaranteed dividend",
          "A loan from the company",
          "A fixed bank deposit"], 0),

        ("NSE and BSE",
         "NSE and BSE are major Indian stock exchanges. Exchanges provide organised systems for trading and market information.",
         "Identify the role of a stock exchange.",
         "What is a stock exchange's central role?",
         ["Guarantee profits",
          "Provide an organised marketplace",
          "Choose stocks for everyone",
          "Remove market risk"], 1),

        ("Your first virtual investment",
         "Paper trading lets learners practise with fictional funds. A simulated result is not proof of future real-world performance.",
         "Complete a virtual order and review its impact.",
         "What does a paper-trading balance represent?",
         ["Real cash at a broker",
          "A guaranteed return",
          "Virtual funds used for practice",
          "A bank account"], 2),
    ]),

    ("Stock Market Basics", [
        ("Shares and ownership",
         "Equity shares represent ownership. Shareholders may benefit if a company performs well, but share prices can also decline.",
         "Explain ownership and price risk.",
         "A share is best described as:",
         ["A company ownership unit",
          "A fixed-interest loan",
          "An insurance policy",
          "A tax receipt"], 0),

        ("IPOs and listing",
         "An initial public offering is when a company offers shares to public investors for the first time. Listing allows shares to trade on an exchange.",
         "Separate an IPO from secondary-market trading.",
         "An IPO is:",
         ["A daily price chart",
          "A company's first public share offering",
          "A type of mutual fund",
          "A guaranteed listing gain"], 1),

        ("Market capitalisation",
         "Market capitalisation is generally share price multiplied by the number of outstanding shares. It is one measure of company size.",
         "Calculate and interpret market capitalisation.",
         "A company has 10 million shares priced at ₹20. Its market cap is:",
         ["₹2 million",
          "₹20 million",
          "₹200 million",
          "₹2 billion"], 2),

        ("Bull and bear markets",
         "A bull market broadly describes rising prices and optimism. A bear market broadly describes falling prices and pessimism.",
         "Recognise broad market conditions.",
         "A prolonged broad market decline is commonly called:",
         ["Bull market",
          "Bear market",
          "IPO",
          "Dividend"], 1),

        ("Reading stock prices",
         "A quote may show last traded price, change, bid, ask, volume and timestamp. Always check how recent the displayed information is.",
         "Interpret a basic market quote.",
         "Why should you check a quote's timestamp?",
         ["Prices never change",
          "To know how recent the data is",
          "It guarantees execution",
          "It shows company profit"], 1),
    ]),

    ("Understanding Investments", [
        ("Mutual funds",
         "A mutual fund pools money from investors and invests according to a stated mandate. Returns and capital are not guaranteed.",
         "Describe pooled investing.",
         "A mutual fund typically:",
         ["Pools investors' money under a mandate",
          "Guarantees a fixed return",
          "Owns only one share",
          "Has no expenses"], 0),

        ("ETFs and index funds",
         "Index funds seek to track an index. ETFs trade on exchanges during market hours. Fund structures and costs vary.",
         "Compare passive fund structures.",
         "An index fund generally aims to:",
         ["Beat every stock",
          "Track a chosen index",
          "Guarantee capital",
          "Avoid all volatility"], 1),

        ("SIP and compounding",
         "A systematic investment plan invests a chosen amount at intervals. Compounding means returns can themselves generate returns.",
         "Understand periodic investing and compounding.",
         "Compounding means:",
         ["Returns may generate further returns",
          "Losses are impossible",
          "Returns are fixed",
          "Fees disappear"], 0),

        ("Dividends",
         "A dividend is a distribution a company may make to shareholders. Companies can reduce, change or omit dividends.",
         "Explain dividends without treating them as guaranteed.",
         "A dividend is:",
         ["Guaranteed interest",
          "A possible distribution to shareholders",
          "A share split",
          "A brokerage fee"], 1),

        ("Diversification",
         "Diversification spreads exposure across assets, sectors or regions. It can reduce concentration risk but cannot eliminate market risk.",
         "Identify concentration and diversification.",
         "Diversification primarily helps reduce:",
         ["All possible losses",
          "Concentration in one investment",
          "Inflation to zero",
          "All fees"], 1),
    ]),

    ("Trading Fundamentals", [
        ("Trading vs investing",
         "Trading often focuses on shorter-term price movements. Investing commonly focuses on longer-term ownership and goals.",
         "Compare time horizons and processes.",
         "Which is commonly associated with a longer time horizon?",
         ["Long-term investing",
          "A one-minute trade",
          "Intraday speculation",
          "A rapid scalp"], 0),

        ("Intraday trading",
         "Intraday positions are opened and closed within the same trading session. Fast decisions, costs and volatility can make this difficult.",
         "Understand intraday mechanics and risks.",
         "Intraday trading generally means:",
         ["Holding for decades",
          "Opening and closing within one session",
          "Buying a fixed deposit",
          "Receiving guaranteed income"], 1),

        ("Swing trading",
         "Swing trading seeks to capture price moves over multiple sessions or weeks. Gaps and changing conditions can cause losses.",
         "Describe a multi-session trade.",
         "Swing trading usually has a time horizon of:",
         ["Seconds only",
          "Several sessions or weeks",
          "Exactly ten years",
          "No defined risk"], 1),

        ("Delivery trading",
         "Delivery trading generally involves buying securities and holding them beyond the day, subject to settlement and account rules.",
         "Distinguish delivery from intraday.",
         "Delivery trading usually involves:",
         ["Holding securities beyond the session",
          "Only simulated cash",
          "No settlement",
          "Guaranteed dividends"], 0),

        ("Market and limit orders",
         "A market order prioritises execution but not a specific price. A limit order sets a maximum buy or minimum sell price but may not execute.",
         "Compare order types and their trade-offs.",
         "What is a key feature of a limit buy order?",
         ["It guarantees execution",
          "It sets the maximum price you are willing to pay",
          "It guarantees profit",
          "It has no price condition"], 1),
    ]),

    ("Technical Analysis", [
        ("Candlestick charts",
         "Candles summarise open, high, low and close for a time interval. They describe past price action, not certain future outcomes.",
         "Read OHLC information.",
         "What does a candle's upper wick show?",
         ["The interval's high above the body",
          "Company revenue",
          "Dividend yield",
          "Trading fees"], 0),

        ("Support and resistance",
         "Support and resistance are analytical zones where buying or selling interest has appeared historically. They are not guaranteed barriers.",
         "Mark possible price zones.",
         "Support is commonly described as an area where:",
         ["Buying interest may emerge",
          "Prices cannot fall",
          "A company issues shares",
          "Trading is suspended forever"], 0),

        ("Trendlines",
         "Trendlines connect selected price points to help describe direction. Different analysts may draw them differently.",
         "Identify an uptrend or downtrend.",
         "A sequence of higher highs and higher lows suggests:",
         ["An uptrend",
          "A guaranteed breakout",
          "A dividend",
          "A flat market"], 0),

        ("Moving averages",
         "A moving average smooths price data over a chosen period. It is lagging and can give false signals in sideways markets.",
         "Explain a moving average's limitations.",
         "A moving average is primarily:",
         ["A smoothed historical price measure",
          "A guaranteed forecast",
          "A company audit",
          "A tax rate"], 0),

        ("RSI and MACD",
         "RSI and MACD are momentum indicators. They can help organise analysis but should not be treated as standalone instructions.",
         "Interpret indicators cautiously.",
         "Why shouldn't RSI alone decide a trade?",
         ["It is always incorrect",
          "Indicators can give false or context-dependent signals",
          "It measures company debt",
          "It guarantees a trend"], 1),
    ]),

    ("Fundamental Analysis", [
        ("Revenue and profit",
         "Revenue is income from business operations before expenses. Profit is what remains after relevant costs and expenses.",
         "Distinguish sales from profit.",
         "Profit is generally:",
         ["Revenue before expenses",
          "What remains after expenses",
          "The share price",
          "The number of shares"], 1),

        ("Balance sheets",
         "A balance sheet reports assets, liabilities and equity at a point in time. It helps assess financial position.",
         "Identify the three main sections.",
         "Which equation is fundamental to a balance sheet?",
         ["Assets = Liabilities + Equity",
          "Profit = Shares × Price",
          "Revenue = Debt − Cash",
          "Assets = Dividends"], 0),

        ("P/E ratio and EPS",
         "EPS is earnings per share. The P/E ratio compares share price with earnings per share; comparisons need context.",
         "Explain common valuation measures.",
         "P/E is commonly calculated as:",
         ["Share price divided by EPS",
          "EPS divided by revenue",
          "Debt divided by cash",
          "Dividend divided by shares"], 0),

        ("Debt and cash flow",
         "Debt creates repayment obligations. Cash flow tracks cash entering and leaving a business. Accounting profit and cash flow can differ.",
         "Look beyond headline profit.",
         "Why examine cash flow as well as profit?",
         ["They are always identical",
          "Cash generation and accounting profit can differ",
          "Cash flow predicts exact prices",
          "It removes all risk"], 1),

        ("Analysing a company",
         "A structured review considers business model, financial statements, competition, governance, valuation and risks.",
         "Create a balanced research checklist.",
         "A sound company review should consider:",
         ["Only recent share-price movement",
          "Only social-media tips",
          "Business, finances, valuation and risks",
          "Only the highest P/E"], 2),
    ]),

    ("Risk Management", [
        ("Understanding investment risk",
         "Risk includes uncertainty about returns, loss of capital, liquidity, inflation and concentration.",
         "Name different forms of risk.",
         "Which statement is correct?",
         ["All shares are safe",
          "Risk cannot be diversified at all",
          "Investment outcomes are uncertain",
          "Higher returns are guaranteed"], 2),

        ("Position sizing",
         "Position sizing decides how much exposure a portfolio takes to an idea. A small position can still lose value.",
         "Calculate exposure as a portfolio share.",
         "A ₹5,000 position in a ₹50,000 portfolio is:",
         ["1%", "5%", "10%", "50%"], 2),

        ("Stop-loss concepts",
         "A stop-loss is an order or planned exit level intended to limit loss, but execution price can differ in fast markets.",
         "Explain intended protection and limitations.",
         "A stop-loss:",
         ["Guarantees the exact exit price",
          "Can help define an exit plan but cannot guarantee a price",
          "Guarantees a profit",
          "Removes market risk"], 1),

        ("Portfolio risk",
         "Portfolio risk depends on each holding's size, volatility and how holdings move together. Holdings in one sector may still be concentrated.",
         "Spot hidden concentration.",
         "A portfolio of five banks is diversified across:",
         ["Many unrelated sectors",
          "Only one sector",
          "All asset classes",
          "No risk"], 1),

        ("Psychology and emotional decisions",
         "Fear, overconfidence and loss aversion can distort decisions. Written rules and review can help make choices more consistent.",
         "Recognise behavioural biases.",
         "Chasing a rising price due to fear of missing out is:",
         ["A valuation method",
          "An emotional bias",
          "A risk-free strategy",
          "A financial statement"], 1),
    ]),

    ("Advanced Market Knowledge", [
        ("Market indices",
         "An index tracks a defined group of securities using a stated methodology. It can be used as a market benchmark.",
         "Explain what an index represents.",
         "Nifty 50 is designed to represent:",
         ["A basket of 50 selected large companies",
          "Every Indian company",
          "Only government bonds",
          "A savings account"], 0),

        ("Sector analysis",
         "Sector analysis compares industries, drivers, cycles and risks. Different sectors respond differently to economic conditions.",
         "Compare sector-specific drivers.",
         "Why compare companies within a sector?",
         ["Their business context may be more comparable",
          "They have identical risks",
          "Their prices must match",
          "They all earn the same profit"], 0),

        ("Economic indicators",
         "Inflation, interest rates, employment and growth data can influence markets, but effects depend on expectations and context.",
         "Explain how macro data may affect markets.",
         "A central bank interest-rate increase can:",
         ["Affect borrowing costs and valuations",
          "Guarantee higher stock prices",
          "Remove inflation instantly",
          "Guarantee company profits"], 0),

        ("Global market connections",
         "Currencies, commodities, overseas markets and global supply chains can affect local companies.",
         "Identify cross-border exposures.",
         "A company importing key materials may be affected by:",
         ["Currency movements",
          "Only local rainfall",
          "No external factors",
          "Guaranteed lower costs"], 0),

        ("Understanding market news",
         "News should be checked for source, date, evidence, context and whether information is already reflected in prices.",
         "Evaluate the quality of a news item.",
         "Before acting on a market headline, first:",
         ["Forward it immediately",
          "Verify source, date and context",
          "Assume it is guaranteed",
          "Ignore the company"], 1),
    ]),

    ("Professional Practice", [
        ("Build an investment portfolio",
         "A portfolio plan starts with goals, time horizon, liquidity needs and risk capacity. Allocation should be justified.",
         "Write a goal-based allocation rationale.",
         "A portfolio plan should begin with:",
         ["A random hot tip",
          "Goals, time horizon and risk capacity",
          "The biggest daily mover",
          "Borrowing capacity"], 1),

        ("Analyse a trading opportunity",
         "A trade plan records a thesis, evidence, invalidation conditions, costs and risk before a simulated order.",
         "Create a structured trade journal entry.",
         "A disciplined plan includes:",
         ["Only a target price",
          "Evidence, risks, costs and exit conditions",
          "A promise of profit",
          "A social-media rumour"], 1),

        ("Manage a simulated market crash",
         "A market shock tests whether a plan is resilient. Review liquidity, concentration, time horizon and assumptions.",
         "Review a portfolio under stress.",
         "During a simulated crash, a useful first step is:",
         ["Panic trade",
          "Review exposure and the original plan",
          "Borrow more",
          "Assume recovery is certain"], 1),

        ("Analyse a financial report",
         "Read management commentary alongside audited statements, notes, cash flow, segment data and risk disclosures.",
         "Find key evidence in a report.",
         "Why read the notes to financial statements?",
         ["They may explain accounting details and risks",
          "They guarantee returns",
          "They replace all statements",
          "They show tomorrow's price"], 0),

        ("Complete a simulated trading week",
         "A trading journal records the reason for each simulated decision, execution assumptions, costs, result and lesson.",
         "Review a week of decisions.",
         "A good weekly review focuses on:",
         ["Only total profit",
          "Process, risk, costs and lessons",
          "Number of trades alone",
          "Copying another trader"], 1),
    ]),

    ("Final Mastery", [
        ("Full investment analysis",
         "Combine business understanding, financial quality, valuation, governance and uncertainty into a balanced written thesis.",
         "Produce a reasoned investment case and counter-case.",
         "A balanced analysis includes:",
         ["Only positive evidence",
          "Evidence for and against the thesis",
          "A guaranteed target",
          "Unverified tips"], 1),

        ("Full technical analysis",
         "Use price structure, volume and indicators as context. Define what would invalidate the interpretation and avoid certainty.",
         "Explain a chart with limitations.",
         "Technical analysis is best treated as:",
         ["A certainty machine",
          "One framework with limitations",
          "A replacement for risk controls",
          "A guarantee"], 1),

        ("Portfolio management challenge",
         "Monitor allocation, concentration, liquidity, costs and whether the portfolio still matches its stated goal.",
         "Review portfolio drift and rationale.",
         "Portfolio rebalancing is intended to:",
         ["Restore a chosen allocation",
          "Guarantee profit",
          "Avoid all taxes",
          "Predict every market move"], 0),

        ("Professional market simulation",
         "This capstone combines research, planning, simulated order entry, risk review and journaling. There is no reward for unnecessary risk.",
         "Complete a documented simulated decision cycle.",
         "Which is a valid outcome of a disciplined process?",
         ["No trade when evidence is weak",
          "Trade every day",
          "Ignore costs",
          "Increase size after every loss"], 0),

        ("Final Academy Examination",
         "Demonstrate broad understanding across the course. The final exam checks learning, not whether someone can predict market prices.",
         "Demonstrate broad understanding across the course.",
         "What does passing this simulator's final exam prove?",
         ["Guaranteed trading success",
          "Completion of this educational assessment",
          "A licence to trade",
          "A guaranteed return"], 1),
    ])
]


LEVELS = []

for world_number, (world_name, lessons) in enumerate(CURRICULUM, 1):
    for lesson_number, item in enumerate(lessons, 1):
        title, lesson, task, question, options, answer = item

        number = (world_number - 1) * 5 + lesson_number

        LEVELS.append({
            "id": number,
            "world": world_number,
            "world_name": world_name,
            "title": title,
            "lesson": lesson,
            "task": task,
            "question": question,
            "options": options,
            "answer": answer,
            "xp": 100
        })


# ============================================================
# PLAYER SAVE DATA
# ============================================================

def default_data():
    return {
        "version": APP_VERSION,
        "name": "",
        "cash": float(STARTING_BALANCE),
        "holdings": {},
        "transactions": [],
        "watchlist": [
            "RELIANCE", "TCS", "INFY", "HDFCBANK"
        ],
        "completed_levels": [],
        "level_scores": {},
        "xp": 0,
        "missions": {},
        "journal": [],
        "challenges": [],
        "created": datetime.now().strftime("%Y-%m-%d")
    }


def load_data():
    base = default_data()

    if not os.path.exists(DATA_FILE):
        return base

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            saved = json.load(file)

        if isinstance(saved, dict):
            for key in base:
                if key in saved:
                    base[key] = saved[key]

        base["cash"] = max(0, float(base.get("cash", STARTING_BALANCE)))

        for key in ["holdings", "level_scores", "missions"]:
            if not isinstance(base.get(key), dict):
                base[key] = {}

        for key in [
            "transactions", "watchlist", "completed_levels",
            "journal", "challenges"
        ]:
            if not isinstance(base.get(key), list):
                base[key] = []

        return base

    except Exception:
        return base


if "player" not in st.session_state:
    st.session_state.player = load_data()

data = st.session_state.player


def save():
    try:
        temporary = DATA_FILE + ".tmp"
        with open(temporary, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)
        os.replace(temporary, DATA_FILE)
    except Exception as error:
        st.error(f"Could not save progress: {error}")


# ============================================================
# SIMULATED MARKET
# ============================================================

ASSETS = {
    "RELIANCE": {
        "name": "Reliance Industries",
        "sector": "Energy",
        "price": 1250,
        "volatility": 0.018
    },
    "TCS": {
        "name": "Tata Consultancy Services",
        "sector": "IT",
        "price": 3200,
        "volatility": 0.015
    },
    "INFY": {
        "name": "Infosys",
        "sector": "IT",
        "price": 1450,
        "volatility": 0.020
    },
    "HDFCBANK": {
        "name": "HDFC Bank",
        "sector": "Banking",
        "price": 1650,
        "volatility": 0.014
    },
    "ICICIBANK": {
        "name": "ICICI Bank",
        "sector": "Banking",
        "price": 1100,
        "volatility": 0.019
    },
    "ITC": {
        "name": "ITC Limited",
        "sector": "FMCG",
        "price": 430,
        "volatility": 0.012
    },
    "SBIN": {
        "name": "State Bank of India",
        "sector": "Banking",
        "price": 750,
        "volatility": 0.022
    },
    "WIPRO": {
        "name": "Wipro",
        "sector": "IT",
        "price": 480,
        "volatility": 0.021
    },
    "TATAMOTORS": {
        "name": "Tata Motors",
        "sector": "Automobile",
        "price": 850,
        "volatility": 0.025
    },
    "BHARTIARTL": {
        "name": "Bharti Airtel",
        "sector": "Telecom",
        "price": 1550,
        "volatility": 0.017
    }
}


if "market_prices" not in st.session_state:
    st.session_state.market_prices = {
        symbol: asset["price"]
        for symbol, asset in ASSETS.items()
    }

if "price_history" not in st.session_state:
    st.session_state.price_history = {
        symbol: [asset["price"]]
        for symbol, asset in ASSETS.items()
    }

if "last_market_update" not in st.session_state:
    st.session_state.last_market_update = time.time()


def get_price(symbol):
    return st.session_state.market_prices[symbol]


def update_market():
    for symbol, asset in ASSETS.items():
        old_price = get_price(symbol)
        movement = random.uniform(
            -asset["volatility"],
            asset["volatility"]
        )

        new_price = max(1, round(old_price * (1 + movement), 2))

        st.session_state.market_prices[symbol] = new_price

        history = st.session_state.price_history[symbol]
        history.append(new_price)

        if len(history) > 100:
            history.pop(0)

    st.session_state.last_market_update = time.time()


def market_update_if_needed():
    if time.time() - st.session_state.last_market_update >= 15:
        update_market()


def price_change(symbol):
    history = st.session_state.price_history[symbol]

    if len(history) < 2:
        return 0

    return history[-1] - history[-2]


def price_change_percent(symbol):
    history = st.session_state.price_history[symbol]

    if len(history) < 2 or history[-2] == 0:
        return 0

    return ((history[-1] - history[-2]) / history[-2]) * 100


# ============================================================
# PORTFOLIO AND VIRTUAL ORDERS
# ============================================================

def get_holding(symbol):
    return data["holdings"].get(
        symbol,
        {"quantity": 0, "average_price": 0}
    )


def portfolio_rows():
    rows = []

    for symbol, holding in data["holdings"].items():
        quantity = int(holding.get("quantity", 0))

        if quantity <= 0:
            continue

        average = float(holding.get("average_price", 0))
        current = get_price(symbol)

        invested = quantity * average
        current_value = quantity * current

        rows.append({
            "Symbol": symbol,
            "Quantity": quantity,
            "Average Price": round(average, 2),
            "Current Price": round(current, 2),
            "Invested": round(invested, 2),
            "Current Value": round(current_value, 2),
            "Virtual P/L": round(current_value - invested, 2)
        })

    return rows


def invested_value():
    return sum(row["Invested"] for row in portfolio_rows())


def current_portfolio_value():
    return sum(row["Current Value"] for row in portfolio_rows())


def virtual_profit_loss():
    return current_portfolio_value() - invested_value()


def simulated_buy(symbol, quantity):
    if symbol not in ASSETS:
        return False, "Invalid asset."

    if quantity <= 0:
        return False, "Quantity must be greater than zero."

    price = get_price(symbol)
    cost = price * quantity

    if cost > data["cash"]:
        return False, "Insufficient virtual balance."

    holding = get_holding(symbol)

    old_quantity = holding["quantity"]
    old_average = holding["average_price"]

    new_quantity = old_quantity + quantity

    new_average = (
        old_quantity * old_average + quantity * price
    ) / new_quantity

    data["holdings"][symbol] = {
        "quantity": new_quantity,
        "average_price": round(new_average, 2)
    }

    data["cash"] -= cost

    data["transactions"].append({
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "symbol": symbol,
        "type": "BUY",
        "quantity": quantity,
        "price": price,
        "total": round(cost, 2)
    })

    save()

    return True, f"Virtual BUY completed: {quantity} units of {symbol}."


def simulated_sell(symbol, quantity):
    if symbol not in ASSETS:
        return False, "Invalid asset."

    if quantity <= 0:
        return False, "Quantity must be greater than zero."

    holding = get_holding(symbol)

    if holding["quantity"] < quantity:
        return False, "You do not have enough virtual units."

    price = get_price(symbol)
    received = price * quantity

    new_quantity = holding["quantity"] - quantity

    if new_quantity == 0:
        data["holdings"][symbol] = {
            "quantity": 0,
            "average_price": 0
        }
    else:
        data["holdings"][symbol] = {
            "quantity": new_quantity,
            "average_price": holding["average_price"]
        }

    data["cash"] += received

    data["transactions"].append({
        "time": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "symbol": symbol,
        "type": "SELL",
        "quantity": quantity,
        "price": price,
        "total": round(received, 2)
    })

    save()

    return True, f"Virtual SELL completed: {quantity} units of {symbol}."


# ============================================================
# LEVEL PROGRESSION
# ============================================================

def completed_levels():
    return sorted(set(
        int(x) for x in data.get("completed_levels", [])
        if 1 <= int(x) <= 50
    ))


def get_current_level():
    completed = completed_levels()

    for number in range(1, 51):
        if number not in completed:
            return number

    return 50


def level_unlocked(number):
    if number == 1:
        return True

    return number - 1 in completed_levels()


def calculate_progress():
    return len(completed_levels()) / 50


def player_rank():
    xp = data.get("xp", 0)

    if xp >= 4500:
        return "🏆 Academy Master"
    if xp >= 3000:
        return "👑 Advanced Learner"
    if xp >= 2000:
        return "🥇 Skilled Learner"
    if xp >= 1000:
        return "⭐ Intermediate Learner"
    if xp >= 400:
        return "📘 Junior Learner"

    return "🌱 Beginner"


def complete_level(number, score):
    if number not in completed_levels():
        data["completed_levels"].append(number)
        data["xp"] += LEVELS[number - 1]["xp"]

    data["level_scores"][str(number)] = score

    save()


# ============================================================
# ASSESSMENTS
# ============================================================

def assessment_questions(level):
    """
    Each level contains its original curriculum question plus
    four additional reasoning questions.
    """

    questions = [
        {
            "question": level["question"],
            "options": level["options"],
            "answer": level["answer"],
            "explanation": level["lesson"]
        }
    ]

    extra = [
        {
            "question": (
                "Which approach is most suitable when studying "
                "this topic?"
            ),
            "options": [
                "Use evidence and understand limitations",
                "Follow an unverified tip",
                "Assume the outcome is guaranteed",
                "Ignore possible risks"
            ],
            "answer": 0,
            "explanation": (
                "A structured, evidence-based approach is more "
                "useful than relying on assumptions."
            )
        },
        {
            "question": (
                "What should you do if the available information "
                "is incomplete?"
            ),
            "options": [
                "Guess and act immediately",
                "Find reliable information before deciding",
                "Assume the best outcome",
                "Ignore the missing information"
            ],
            "answer": 1,
            "explanation": (
                "Missing information is a reason to investigate "
                "further, not to pretend that uncertainty is gone."
            )
        },
        {
            "question": (
                "Which statement shows a good understanding "
                "of financial uncertainty?"
            ),
            "options": [
                "Every decision makes a profit",
                "Past results guarantee future results",
                "Outcomes can differ from expectations",
                "Risk only exists when prices fall"
            ],
            "answer": 2,
            "explanation": (
                "Financial outcomes are uncertain. Even a carefully "
                "considered decision can turn out differently."
            )
        },
        {
            "question": (
                "What is a useful final step after completing "
                "a learning exercise?"
            ),
            "options": [
                "Forget the result",
                "Review the reasoning and mistakes",
                "Repeat the same mistake",
                "Focus only on the score"
            ],
            "answer": 1,
            "explanation": (
                "Reviewing your reasoning helps identify what "
                "you understood and what needs more practice."
            )
        }
    ]

    questions.extend(extra)

    random.Random(level["id"]).shuffle(questions[1:])

    return questions


def show_assessment(number):
    level = LEVELS[number - 1]
    questions = assessment_questions(level)

    st.title(f"📝 Level {number} Assessment")
    st.caption(f"{level['world_name']} · {level['title']}")

    st.info(
        "Answer all five questions. You need 70% to pass. "
        "You can retry after reviewing the lesson."
    )

    with st.form(f"assessment_{number}"):
        answers = []

        for index, question in enumerate(questions):
            st.markdown(
                f"**Question {index + 1}. {question['question']}**"
            )

            selected = st.radio(
                "Select your answer",
                question["options"],
                key=f"test_{number}_{index}",
                index=None
            )

            answers.append(selected)

        submitted = st.form_submit_button(
            "Submit Final Assessment",
            type="primary",
            use_container_width=True
        )

    if submitted:
        correct = 0

        for index, selected in enumerate(answers):
            question = questions[index]

            if selected == question["options"][question["answer"]]:
                correct += 1

        percentage = correct / len(questions) * 100

        st.divider()
        st.subheader("Your Result")

        st.metric(
            "Your Score",
            f"{percentage:.0f}%"
        )

        st.write(f"Correct answers: {correct}/{len(questions)}")

        for index, question in enumerate(questions):
            if answers[index] == question["options"][question["answer"]]:
                st.success(f"Q{index + 1}: Correct")
            else:
                st.error(
                    f"Q{index + 1}: Correct answer: "
                    f"{question['options'][question['answer']]}"
                )

            st.caption(question["explanation"])

        if percentage >= PASS_MARK:
            complete_level(number, percentage)

            st.success(
                f"🎉 Level {number} completed! "
                f"You earned {level['xp']} XP."
            )

            st.balloons()

            if number < 50:
                st.write(f"🔓 Level {number + 1} is now unlocked.")

        else:
            st.warning(
                "You have not passed yet. Review the lesson "
                "and try the assessment again."
            )

        if st.button("Return to Level Map"):
            st.session_state.page = "levels"
            st.rerun()


# ============================================================
# PRACTICAL MISSIONS
# ============================================================

def mission_data(number):
    """
    A virtual scenario is generated for every level.
    The mission rewards reasoning, not risky trading.
    """

    level = LEVELS[number - 1]

    scenarios = [
        (
            "Research Mission",
            "You have found information about a company, but some details are missing.",
            "What should you do first?",
            [
                "Verify the source and gather missing information",
                "Immediately make a decision",
                "Believe the first social-media post",
                "Assume the outcome is guaranteed"
            ],
            0,
            "Good research begins by checking evidence and identifying gaps."
        ),
        (
            "Decision Mission",
            "A fictional asset has moved sharply. You do not yet understand why.",
            "What is the most thoughtful response?",
            [
                "Make a rushed decision",
                "Review the information and consider uncertainty",
                "Copy another person's decision",
                "Ignore the change completely"
            ],
            1,
            "A price movement alone does not explain the reason behind it."
        ),
        (
            "Risk Mission",
            "Your virtual portfolio contains several holdings from the same sector.",
            "What should you investigate?",
            [
                "Whether your portfolio is concentrated",
                "How to borrow more virtual money",
                "How to guarantee profit",
                "How to ignore all risks"
            ],
            0,
            "Several holdings in one sector can still create concentration risk."
        ),
        (
            "Learning Mission",
            "You have completed a practice exercise and received an unexpected result.",
            "What is the best next step?",
            [
                "Delete the result",
                "Review your assumptions and reasoning",
                "Blame the simulator",
                "Repeat without learning anything"
            ],
            1,
            "A review helps turn an unexpected result into a learning opportunity."
        ),
        (
            "Evidence Mission",
            "Two sources give different explanations about the same company.",
            "What should you do?",
            [
                "Automatically trust the more exciting claim",
                "Compare source quality, dates and evidence",
                "Choose whichever claim promises a better outcome",
                "Ignore both without checking"
            ],
            1,
            "Comparing reliable evidence is better than selecting a claim based on excitement."
        )
    ]

    return scenarios[(number - 1) % len(scenarios)]


def show_mission(number):
    level = LEVELS[number - 1]

    st.title(f"🎯 Level {number} Practical Mission")
    st.subheader(level["title"])

    title, scenario, question, options, correct, explanation = mission_data(number)

    st.markdown(f"### {title}")
    st.write(scenario)

    st.info(
        f"**Your learning task:** {level['task']}"
    )

    selected = st.radio(
        question,
        options,
        key=f"mission_choice_{number}",
        index=None
    )

    if st.button("Check Mission", type="primary"):
        if selected is None:
            st.warning("Select an answer first.")
        elif options.index(selected) == correct:
            st.success("Mission completed! ⭐")
            st.write(explanation)

            data["missions"][str(number)] = True
            save()

            st.session_state.mission_passed = True

        else:
            st.error("Not quite. Review the explanation and try again.")
            st.info(explanation)

    if data["missions"].get(str(number), False):
        st.success("✅ Mission already completed.")

    st.divider()

    if st.button("Go to Final Assessment"):
        st.session_state.page = "quiz"
        st.rerun()


# ============================================================
# DASHBOARD
# ============================================================

def show_dashboard():
    current = get_current_level()
    completed = len(completed_levels())

    st.markdown("""
    <div class="hero">
        <h1>🎮 GrowwSim Academy</h1>
        <p>Your virtual journey to understanding markets.</p>
        <p><b>Learn · Practise · Test · Unlock · Earn XP</b></p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("⭐ XP", data["xp"])
    col2.metric("🏆 Levels", f"{completed}/50")
    col3.metric("🎯 Current Level", current)
    col4.metric("🏅 Rank", player_rank())

    st.progress(calculate_progress())

    st.divider()

    st.subheader("🚀 Continue Your Adventure")

    level = LEVELS[current - 1]

    st.markdown(f"""
    **Level {current}: {level['title']}**

    World {level['world']}: {level['world_name']}

    {level['lesson']}
    """)

    if st.button(
        f"▶ PLAY LEVEL {current}",
        type="primary",
        use_container_width=True
    ):
        st.session_state.selected_level = current
        st.session_state.page = "lesson"
        st.rerun()

    st.divider()

    st.subheader("🗺️ Your Game Progress")

    world_columns = st.columns(5)

    for index in range(10):
        first = index * 5 + 1
        last = first + 4

        world_completed = sum(
            1 for number in range(first, last + 1)
            if number in completed_levels()
        )

        with world_columns[index % 5]:
            st.metric(
                f"World {index + 1}",
                f"{world_completed}/5"
            )

    st.divider()

    st.subheader("💼 Virtual Simulator")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Virtual Cash",
        f"₹{data['cash']:,.2f}"
    )

    col2.metric(
        "Portfolio Value",
        f"₹{current_portfolio_value():,.2f}"
    )

    col3.metric(
        "Virtual P/L",
        f"₹{virtual_profit_loss():,.2f}"
    )

    st.caption(
        "All balances and prices are fictional practice data."
    )


# ============================================================
# LEVEL MAP
# ============================================================

def show_levels():
    st.title("🗺️ 50-Level Learning Map")

    st.write(
        "Complete each level to unlock the next one. "
        "Each level contains a lesson, mission and assessment."
    )

    completed = len(completed_levels())

    st.progress(calculate_progress())

    st.write(
        f"**Progress:** {completed}/50 levels completed · "
        f"**XP:** {data['xp']}"
    )

    for world_number, (world_name, _) in enumerate(CURRICULUM, 1):
        first = (world_number - 1) * 5 + 1
        last = first + 4

        world_done = sum(
            1 for number in range(first, last + 1)
            if number in completed_levels()
        )

        with st.expander(
            f"🌍 World {world_number}: {world_name} "
            f"({world_done}/5 completed)",
            expanded=(world_number == LEVELS[get_current_level() - 1]["world"])
        ):
            columns = st.columns(5)

            for number in range(first, last + 1):
                level = LEVELS[number - 1]

                is_done = number in completed_levels()
                unlocked = level_unlocked(number)

                with columns[number - first]:
                    if is_done:
                        st.success(f"✅ Level {number}")
                    elif unlocked:
                        st.info(f"🔓 Level {number}")
                    else:
                        st.warning(f"🔒 Level {number}")

                    st.caption(level["title"])

                    if unlocked:
                        if st.button(
                            "OPEN",
                            key=f"open_level_{number}",
                            use_container_width=True
                        ):
                            st.session_state.selected_level = number
                            st.session_state.page = "lesson"
                            st.rerun()


# ============================================================
# LESSON SCREEN
# ============================================================

def show_lesson():
    number = st.session_state.get("selected_level", get_current_level())
    level = LEVELS[number - 1]

    st.title(f"📘 Level {number}: {level['title']}")

    st.caption(
        f"World {level['world']}: {level['world_name']}"
    )

    st.progress(number / 50)

    st.subheader("Learn")

    st.write(level["lesson"])

    st.divider()

    st.subheader("Learning Objective")

    st.write(level["task"])

    st.divider()

    st.subheader("Your Level Journey")

    steps = [
        ("1", "Read the lesson"),
        ("2", "Complete the practical mission"),
        ("3", "Pass the five-question assessment"),
        ("4", "Earn XP and unlock the next level")
    ]

    for step, description in steps:
        st.write(f"**{step}.** {description}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🎯 Start Practical Mission", type="primary"):
            st.session_state.page = "mission"
            st.rerun()

    with col2:
        if st.button("📝 Start Assessment"):
            st.session_state.page = "quiz"
            st.rerun()

    if number > 1:
        st.caption(
            f"Previous level: {LEVELS[number - 2]['title']}"
        )


# ============================================================
# GUIDEBOOK
# ============================================================

GUIDEBOOK = {
    "Getting Started": [
        ("What this simulator is",
         "GrowwSim uses fictional prices and virtual funds. It is not a broker, exchange or investment adviser."),
        ("Saving, investing and trading",
         "Saving prioritises access and stability. Investing generally involves ownership or lending for a longer-term goal. Trading focuses on price movements."),
        ("Paper trading",
         "Paper trading allows learners to practise with fictional funds. It cannot prove future real-world performance.")
    ],
    "Markets and Instruments": [
        ("Shares",
         "A share represents a fractional ownership interest in a company."),
        ("Exchanges and indices",
         "Exchanges provide organised trading infrastructure. Indices measure a selected basket of securities."),
        ("Mutual funds and ETFs",
         "Funds pool money under a mandate. ETFs trade on exchanges; mutual fund dealing processes differ."),
        ("Bonds",
         "Bonds are debt instruments. Their prices can change with interest rates, credit quality and liquidity.")
    ],
    "Trading Mechanics": [
        ("Market orders",
         "Market orders prioritise execution rather than a specific price."),
        ("Limit orders",
         "Limit orders specify a price condition but may not execute."),
        ("Liquidity and slippage",
         "Liquidity describes how easily an asset can be traded. Slippage is the difference between expected and actual execution price."),
        ("Trading costs",
         "Trades can involve brokerage, taxes, exchange charges and spreads.")
    ],
    "Research and Analysis": [
        ("Technical analysis",
         "Charts and indicators organise historical price and volume information. They are not reliable predictions."),
        ("Fundamental analysis",
         "Review business model, financial statements, competitive position, governance, valuation and risks."),
        ("News literacy",
         "Verify the publisher, date, original document and context. Separate confirmed facts from rumours.")
    ],
    "Risk and Conduct": [
        ("Diversification",
         "Diversification may reduce concentration but cannot remove market-wide risk."),
        ("Position sizing",
         "Position sizing controls how much exposure a portfolio takes to an idea."),
        ("Behavioural discipline",
         "Avoid FOMO, revenge trading, overconfidence and confirmation bias."),
        ("Regulatory awareness",
         "Learn about SEBI, NSE, BSE, investor rights and official risk documents.")
    ]
}


def show_guidebook():
    st.title("📚 Trading and Investing Guidebook")

    st.write(
        "Use this guidebook to revise topics before "
        "attempting your level assessments."
    )

    for section, topics in GUIDEBOOK.items():
        with st.expander(section):
            for title, content in topics:
                st.markdown(f"### {title}")
                st.write(content)
                st.divider()


# ============================================================
# MARKET OVERVIEW
# ============================================================

def show_market():
    st.title("📊 Simulated Market Overview")

    st.info(
        "These are fictional simulator prices, not live exchange prices."
    )

    rows = []

    for symbol, asset in ASSETS.items():
        rows.append({
            "Symbol": symbol,
            "Company": asset["name"],
            "Sector": asset["sector"],
            "Virtual Price": get_price(symbol),
            "Change": price_change(symbol),
            "Change %": price_change_percent(symbol)
        })

    df = pd.DataFrame(rows)

    search = st.text_input("Search company, symbol or sector")

    if search:
        mask = (
            df["Symbol"].str.contains(search, case=False)
            | df["Company"].str.contains(search, case=False)
            | df["Sector"].str.contains(search, case=False)
        )
        df = df[mask]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🎲 Generate New Virtual Market Movement"):
        update_market()
        st.success("Fictional market prices updated.")
        st.rerun()


# ============================================================
# ASSET EXPLORER
# ============================================================

def show_asset():
    st.title("🔍 Asset Explorer")

    symbol = st.selectbox(
        "Choose an asset",
        list(ASSETS.keys())
    )

    asset = ASSETS[symbol]

    col1, col2, col3 = st.columns(3)

    col1.metric("Virtual Price", f"₹{get_price(symbol):,.2f}")
    col2.metric("Price Change", f"₹{price_change(symbol):,.2f}")
    col3.metric("Change %", f"{price_change_percent(symbol):.2f}%")

    st.subheader(asset["name"])
    st.write(f"**Symbol:** {symbol}")
    st.write(f"**Sector:** {asset['sector']}")

    st.subheader("Fictional Price History")

    st.line_chart(
        pd.DataFrame({
            "Virtual Price": st.session_state.price_history[symbol]
        })
    )

    st.caption(
        "This chart uses generated practice data."
    )

    if st.button("Add to Watchlist"):
        if symbol not in data["watchlist"]:
            data["watchlist"].append(symbol)
            save()
            st.success("Added to watchlist.")
        else:
            st.info("Already in your watchlist.")


# ============================================================
# PRACTICE ORDER TERMINAL
# ============================================================

def show_orders():
    st.title("🖥️ Practice Order Terminal")

    st.warning(
        "Virtual practice only. This does not connect to Groww, "
        "a broker, bank account or stock exchange."
    )

    symbol = st.selectbox(
        "Select fictional asset",
        list(ASSETS.keys())
    )

    st.metric(
        "Simulated Price",
        f"₹{get_price(symbol):,.2f}"
    )

    quantity = st.number_input(
        "Virtual quantity",
        min_value=1,
        max_value=10000,
        value=1,
        step=1
    )

    total = get_price(symbol) * quantity

    st.metric(
        "Estimated virtual order value",
        f"₹{total:,.2f}"
    )

    st.caption(
        f"Available virtual balance: ₹{data['cash']:,.2f}"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Practice BUY", use_container_width=True):
            success, message = simulated_buy(symbol, int(quantity))

            if success:
                st.success(message)
            else:
                st.error(message)

    with col2:
        if st.button("Practice SELL", use_container_width=True):
            success, message = simulated_sell(symbol, int(quantity))

            if success:
                st.success(message)
            else:
                st.error(message)


# ============================================================
# PORTFOLIO
# ============================================================

def show_portfolio():
    st.title("💼 Virtual Portfolio")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Virtual Cash", f"₹{data['cash']:,.2f}")
    col2.metric("Invested", f"₹{invested_value():,.2f}")
    col3.metric("Current Value", f"₹{current_portfolio_value():,.2f}")
    col4.metric("Virtual P/L", f"₹{virtual_profit_loss():,.2f}")

    rows = portfolio_rows()

    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Portfolio Allocation")

        st.bar_chart(
            df.set_index("Symbol")["Current Value"]
        )
    else:
        st.info(
            "Your virtual portfolio is empty. "
            "Use the practice terminal to learn how orders work."
        )


# ============================================================
# WATCHLIST
# ============================================================

def show_watchlist():
    st.title("⭐ Watchlist")

    if data["watchlist"]:
        rows = []

        for symbol in data["watchlist"]:
            if symbol in ASSETS:
                rows.append({
                    "Symbol": symbol,
                    "Company": ASSETS[symbol]["name"],
                    "Virtual Price": get_price(symbol),
                    "Sector": ASSETS[symbol]["sector"]
                })

        if rows:
            st.dataframe(
                pd.DataFrame(rows),
                use_container_width=True,
                hide_index=True
            )

        remove_symbol = st.selectbox(
            "Remove an asset",
            ["None"] + data["watchlist"]
        )

        if remove_symbol != "None":
            if st.button("Remove from Watchlist"):
                data["watchlist"].remove(remove_symbol)
                save()
                st.rerun()
    else:
        st.info("Your watchlist is empty.")

    available = [
        symbol for symbol in ASSETS
        if symbol not in data["watchlist"]
    ]

    if available:
        new_symbol = st.selectbox(
            "Add an asset",
            available,
            key="watchlist_add"
        )

        if st.button("Add Asset"):
            data["watchlist"].append(new_symbol)
            save()
            st.success("Asset added.")
            st.rerun()


# ============================================================
# TRADE HISTORY
# ============================================================

def show_history():
    st.title("📜 Virtual Order History")

    if data["transactions"]:
        df = pd.DataFrame(data["transactions"])
        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No virtual orders have been placed yet.")


# ============================================================
# CHALLENGES
# ============================================================

CHALLENGES = [
    {
        "id": 1,
        "title": "Market Explorer",
        "description": "Add five different assets to your watchlist.",
        "requirement": "watchlist"
    },
    {
        "id": 2,
        "title": "Portfolio Learner",
        "description": "Understand how multiple virtual holdings appear in a portfolio.",
        "requirement": "portfolio"
    },
    {
        "id": 3,
        "title": "Learning Starter",
        "description": "Complete five learning levels.",
        "requirement": "levels5"
    },
    {
        "id": 4,
        "title": "Risk Awareness",
        "description": "Complete the Risk Management world.",
        "requirement": "levels35"
    },
    {
        "id": 5,
        "title": "Academy Graduate",
        "description": "Complete all 50 learning levels.",
        "requirement": "levels50"
    }
]


def challenge_available(challenge):
    requirement = challenge["requirement"]

    if requirement == "watchlist":
        return len(data["watchlist"]) >= 5

    if requirement == "portfolio":
        return len(portfolio_rows()) >= 2

    if requirement == "levels5":
        return len(completed_levels()) >= 5

    if requirement == "levels35":
        return all(number in completed_levels() for number in range(31, 36))

    if requirement == "levels50":
        return len(completed_levels()) == 50

    return False


def show_challenges():
    st.title("🏆 Practice Challenges")

    st.write(
        "Challenges reward learning and understanding, "
        "not taking bigger risks or making more virtual trades."
    )

    for challenge in CHALLENGES:
        with st.container(border=True):
            st.subheader(challenge["title"])
            st.write(challenge["description"])

            if challenge["id"] in data["challenges"]:
                st.success("🏅 Achievement claimed")

            elif challenge_available(challenge):
                if st.button(
                    "Claim Achievement",
                    key=f"claim_{challenge['id']}"
                ):
                    data["challenges"].append(challenge["id"])
                    save()
                    st.success("Achievement unlocked!")
                    st.rerun()

            else:
                st.info("Complete the challenge requirements first.")


# ============================================================
# ACHIEVEMENTS
# ============================================================

def show_achievements():
    st.title("🎖 Achievements")

    completed = len(completed_levels())

    achievements = [
        (1, "🌱 First Steps", 1),
        (2, "📘 Curious Learner", 5),
        (3, "⭐ Junior Learner", 10),
        (4, "🥇 Intermediate Learner", 20),
        (5, "🏅 Skilled Learner", 30),
        (6, "👑 Advanced Learner", 40),
        (7, "🏆 Academy Graduate", 50)
    ]

    for _, title, required in achievements:
        if completed >= required:
            st.success(title)
        else:
            st.write(f"🔒 {title} — Complete {required} levels")

    st.divider()

    st.subheader("Challenge Achievements")

    for challenge in CHALLENGES:
        if challenge["id"] in data["challenges"]:
            st.success(f"🏅 {challenge['title']}")
        else:
            st.write(f"🔒 {challenge['title']}")


# ============================================================
# JOURNAL
# ============================================================

def show_journal():
    st.title("📓 Learning Journal")

    st.write(
        "Record what you learned from a lesson or virtual scenario."
    )

    topic = st.text_input("Journal title")

    reflection = st.text_area(
        "What did you learn?",
        height=150
    )

    if st.button("Save Journal Entry"):
        if not topic.strip() or not reflection.strip():
            st.warning("Enter a title and reflection.")
        else:
            data["journal"].append({
                "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "topic": topic.strip(),
                "reflection": reflection.strip()
            })

            save()
            st.success("Journal entry saved.")
            st.rerun()

    st.divider()

    st.subheader("Previous Entries")

    if data["journal"]:
        for entry in reversed(data["journal"]):
            with st.expander(
                f"{entry['date']} — {entry['topic']}"
            ):
                st.write(entry["reflection"])
    else:
        st.info("No journal entries yet.")


# ============================================================
# SETTINGS
# ============================================================

def reset_simulator():
    fresh = default_data()

    st.session_state.player = fresh

    global data
    data = st.session_state.player

    save()


def show_settings():
    st.title("⚙️ Settings")

    st.subheader("Player Profile")

    name = st.text_input(
        "Player name",
        value=data.get("name", "")
    )

    if st.button("Save Profile"):
        data["name"] = name.strip()
        save()
        st.success("Profile saved.")

    st.divider()

    st.subheader("Simulator Information")

    st.write(
        "GrowwSim Academy is an educational application "
        "using fictional market data and virtual money."
    )

    st.write(
        "It does not connect to a real broker, bank account "
        "or stock exchange."
    )

    st.divider()

    st.subheader("Learning Progress")

    st.write(
        f"Completed levels: {len(completed_levels())}/50"
    )

    st.progress(calculate_progress())

    st.divider()

    st.subheader("Reset Simulator")

    st.warning(
        "Resetting deletes your virtual holdings, virtual orders, "
        "XP, achievements and learning progress."
    )

    confirm = st.checkbox(
        "I understand that my saved simulator progress will be reset."
    )

    if st.button(
        "Reset All Progress",
        disabled=not confirm
    ):
        reset_simulator()
        st.success("Simulator has been reset.")
        st.rerun()


# ============================================================
# INTRODUCTION
# ============================================================

def show_intro():
    st.markdown("""
    <div class="hero">
        <h1>🚀 Welcome to GrowwSim Academy</h1>
        <p>Learn financial concepts through a virtual learning game.</p>
    </div>
    """, unsafe_allow_html=True)

    st.info("""
    **Educational simulator only**

    - No real money is used.
    - All market prices are fictional.
    - All orders are simulated.
    - No real brokerage account is connected.
    """)

    st.subheader("Your Learning Journey")

    st.write("📘 Learn concepts through 50 levels.")
    st.write("🎯 Complete practical missions.")
    st.write("📝 Attempt assessments.")
    st.write("⭐ Earn XP and achievements.")
    st.write("🗺️ Unlock new learning worlds.")

    if st.button(
        "Start My Learning Journey",
        type="primary",
        use_container_width=True
    ):
        st.session_state.intro_complete = True
        st.session_state.page = "dashboard"
        st.rerun()


# ============================================================
# NAVIGATION
# ============================================================

PAGES = {
    "🏠 Dashboard": "dashboard",
    "🗺️ 50 Learning Levels": "levels",
    "📚 Guidebook": "guidebook",
    "📊 Market Overview": "market",
    "🔍 Asset Explorer": "asset",
    "⭐ Watchlist": "watchlist",
    "💼 Virtual Portfolio": "portfolio",
    "🖥️ Practice Order Terminal": "orders",
    "📜 Virtual Order History": "history",
    "🎯 Practice Challenges": "challenges",
    "🎖 Achievements": "achievements",
    "📓 Learning Journal": "journal",
    "⚙️ Settings": "settings"
}


def show_sidebar():
    with st.sidebar:
        st.title("🎮 GrowwSim")
        st.caption("Academy Learning Game")

        st.metric("⭐ XP", data["xp"])
        st.metric("🏆 Completed", f"{len(completed_levels())}/50")

        st.divider()

        for label, page in PAGES.items():
            if st.button(
                label,
                use_container_width=True,
                key=f"nav_{page}"
            ):
                st.session_state.page = page
                st.rerun()

        st.divider()

        st.caption(
            f"Virtual Balance: ₹{data['cash']:,.2f}"
        )

        st.caption("Fictional learning environment only.")


# ============================================================
# MAIN ROUTER
# ============================================================

def main():
    market_update_if_needed()

    if "page" not in st.session_state:
        st.session_state.page = "dashboard"

    if "intro_complete" not in st.session_state:
        st.session_state.intro_complete = False

    if not st.session_state.intro_complete:
        show_intro()
        return

    show_sidebar()

    page = st.session_state.page

    if page == "dashboard":
        show_dashboard()

    elif page == "levels":
        show_levels()

    elif page == "lesson":
        show_lesson()

    elif page == "mission":
        show_mission(
            st.session_state.get("selected_level", get_current_level())
        )

    elif page == "quiz":
        show_assessment(
            st.session_state.get("selected_level", get_current_level())
        )

    elif page == "guidebook":
        show_guidebook()

    elif page == "market":
        show_market()

    elif page == "asset":
        show_asset()

    elif page == "orders":
        show_orders()

    elif page == "portfolio":
        show_portfolio()

    elif page == "watchlist":
        show_watchlist()

    elif page == "history":
        show_history()

    elif page == "challenges":
        show_challenges()

    elif page == "achievements":
        show_achievements()

    elif page == "journal":
        show_journal()

    elif page == "settings":
        show_settings()

    else:
        st.error("Page not found.")

        if st.button("Return to Dashboard"):
            st.session_state.page = "dashboard"
            st.rerun()


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":
    main()