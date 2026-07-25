"""
CloudSync Pro — FAQ Chatbot
=============================
A premium, visually stunning Streamlit chatbot with glassmorphism,
animated gradients, micro-interactions, and a polished dark theme.
"""

import time
import streamlit as st
from matcher import FAQMatcher

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="CloudSync Pro — AI Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Premium CSS — Dark theme with glassmorphism, animations & micro-interactions
# ---------------------------------------------------------------------------
st.markdown("""
<style>
/* ═══════════════════════════════════════════════════════════════════════════
   IMPORTS & VARIABLES
   ═══════════════════════════════════════════════════════════════════════════ */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg-deep: #06080f;
    --bg-primary: #0a0e1a;
    --bg-card: rgba(15, 20, 35, 0.75);
    --bg-glass: rgba(18, 24, 42, 0.6);
    --bg-glass-hover: rgba(25, 32, 55, 0.8);
    --bg-input: rgba(12, 16, 28, 0.9);

    --accent-1: #6366f1;        /* Indigo */
    --accent-2: #8b5cf6;        /* Purple */
    --accent-3: #06b6d4;        /* Cyan */
    --accent-4: #f472b6;        /* Pink */
    --accent-glow: rgba(99, 102, 241, 0.15);

    --gradient-main: linear-gradient(135deg, #6366f1 0%, #8b5cf6 40%, #06b6d4 100%);
    --gradient-warm: linear-gradient(135deg, #f472b6 0%, #8b5cf6 100%);
    --gradient-cool: linear-gradient(135deg, #06b6d4 0%, #6366f1 100%);
    --gradient-subtle: linear-gradient(135deg, rgba(99,102,241,0.1) 0%, rgba(6,182,212,0.05) 100%);

    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --text-muted: #64748b;
    --text-accent: #a5b4fc;

    --border: rgba(255,255,255,0.06);
    --border-glow: rgba(99,102,241,0.3);

    --green: #34d399;
    --green-bg: rgba(52,211,153,0.1);
    --amber: #fbbf24;
    --amber-bg: rgba(251,191,36,0.1);
    --red: #f87171;
    --red-bg: rgba(248,113,113,0.1);

    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 20px;
    --radius-xl: 28px;
    --radius-full: 9999px;

    --shadow-sm: 0 2px 8px rgba(0,0,0,0.15);
    --shadow-md: 0 8px 24px rgba(0,0,0,0.2);
    --shadow-lg: 0 16px 48px rgba(0,0,0,0.3);
    --shadow-glow: 0 0 30px rgba(99,102,241,0.15);
    --shadow-glow-strong: 0 0 60px rgba(99,102,241,0.25);

    --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* ═══════════════════════════════════════════════════════════════════════════
   GLOBAL RESET & BACKGROUND
   ═══════════════════════════════════════════════════════════════════════════ */
html, body, [data-testid="stApp"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: var(--text-primary) !important;
}

[data-testid="stApp"] {
    background: var(--bg-deep) !important;
    background-image:
        radial-gradient(ellipse 80% 60% at 10% 20%, rgba(99,102,241,0.08) 0%, transparent 60%),
        radial-gradient(ellipse 60% 50% at 90% 80%, rgba(6,182,212,0.06) 0%, transparent 60%),
        radial-gradient(ellipse 40% 40% at 50% 10%, rgba(139,92,246,0.05) 0%, transparent 50%) !important;
}

/* Hide Streamlit chrome */
header[data-testid="stHeader"] { display: none !important; }
footer { display: none !important; }
#MainMenu { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }

/* Main content padding */
.stMainBlockContainer, [data-testid="stMainBlockContainer"] {
    padding-top: 1rem !important;
    max-width: 900px !important;
}

/* ═══════════════════════════════════════════════════════════════════════════
   HERO BANNER
   ═══════════════════════════════════════════════════════════════════════════ */
.hero {
    position: relative;
    overflow: hidden;
    border-radius: var(--radius-lg);
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    background: var(--gradient-main);
    box-shadow: var(--shadow-glow-strong), var(--shadow-lg);
}
.hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, transparent 50%);
    pointer-events: none;
}
.hero::after {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 70%);
    border-radius: 50%;
    pointer-events: none;
    animation: float 6s ease-in-out infinite;
}
.hero-icon {
    font-size: 2.2rem;
    margin-bottom: 0.4rem;
    display: inline-block;
    animation: pulse-glow 2s ease-in-out infinite;
}
.hero h1 {
    margin: 0;
    font-size: 1.75rem;
    font-weight: 800;
    color: #fff;
    letter-spacing: -0.5px;
    line-height: 1.2;
}
.hero p {
    margin: 0.5rem 0 0;
    font-size: 0.92rem;
    color: rgba(255,255,255,0.8);
    font-weight: 400;
    line-height: 1.5;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    margin-top: 0.8rem;
    padding: 5px 14px;
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    border-radius: var(--radius-full);
    font-size: 0.75rem;
    font-weight: 600;
    color: #fff;
    letter-spacing: 0.5px;
    border: 1px solid rgba(255,255,255,0.2);
}

/* ═══════════════════════════════════════════════════════════════════════════
   WELCOME / EMPTY STATE
   ═══════════════════════════════════════════════════════════════════════════ */
.welcome-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.5rem 0;
}
.welcome-card {
    background: var(--bg-glass);
    backdrop-filter: blur(16px);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.4rem;
    transition: var(--transition);
    cursor: default;
    position: relative;
    overflow: hidden;
}
.welcome-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--gradient-main);
    opacity: 0;
    transition: opacity 0.3s;
}
.welcome-card:hover {
    border-color: var(--border-glow);
    background: var(--bg-glass-hover);
    transform: translateY(-2px);
    box-shadow: var(--shadow-glow);
}
.welcome-card:hover::before {
    opacity: 1;
}
.welcome-card-icon {
    font-size: 1.6rem;
    margin-bottom: 0.6rem;
    display: block;
}
.welcome-card h4 {
    margin: 0 0 0.3rem;
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--text-primary);
}
.welcome-card p {
    margin: 0;
    font-size: 0.8rem;
    color: var(--text-secondary);
    line-height: 1.45;
}

/* ═══════════════════════════════════════════════════════════════════════════
   SUGGESTION PILLS
   ═══════════════════════════════════════════════════════════════════════════ */
.pill-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.6rem;
}

/* Override Streamlit button styles */
div.stButton > button[kind="secondary"] {
    border-radius: var(--radius-full) !important;
    font-size: 0.82rem !important;
    padding: 0.45rem 1.15rem !important;
    border: 1px solid rgba(99,102,241,0.25) !important;
    background: rgba(99,102,241,0.06) !important;
    color: var(--text-accent) !important;
    transition: var(--transition) !important;
    font-weight: 500 !important;
    white-space: nowrap !important;
    backdrop-filter: blur(8px) !important;
}
div.stButton > button[kind="secondary"]:hover {
    background: rgba(99,102,241,0.15) !important;
    border-color: var(--accent-1) !important;
    color: #c7d2fe !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(99,102,241,0.2) !important;
}
div.stButton > button[kind="secondary"]:active {
    transform: translateY(0) !important;
}

/* ═══════════════════════════════════════════════════════════════════════════
   CHAT MESSAGES
   ═══════════════════════════════════════════════════════════════════════════ */
.chat-wrapper {
    margin-bottom: 0.8rem;
    animation: slideUp 0.4s cubic-bezier(0.16, 1, 0.3, 1);
}

/* User bubble */
.user-msg {
    display: flex;
    justify-content: flex-end;
    margin-bottom: 0.4rem;
}
.user-msg .bubble {
    max-width: 75%;
    background: var(--gradient-main);
    color: #fff;
    padding: 0.9rem 1.3rem;
    border-radius: var(--radius-md) var(--radius-md) 6px var(--radius-md);
    font-size: 0.9rem;
    line-height: 1.55;
    font-weight: 450;
    box-shadow: 0 4px 16px rgba(99,102,241,0.25);
    position: relative;
}

/* Bot bubble */
.bot-msg {
    display: flex;
    justify-content: flex-start;
    gap: 0.7rem;
    margin-bottom: 0.4rem;
    align-items: flex-start;
}
.bot-avatar {
    width: 36px;
    height: 36px;
    border-radius: var(--radius-sm);
    background: var(--gradient-cool);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
    box-shadow: 0 2px 8px rgba(6,182,212,0.2);
}
.bot-msg .bubble {
    max-width: 80%;
    background: var(--bg-glass);
    backdrop-filter: blur(16px);
    color: var(--text-primary);
    padding: 1rem 1.4rem;
    border-radius: 6px var(--radius-md) var(--radius-md) var(--radius-md);
    font-size: 0.9rem;
    line-height: 1.6;
    border: 1px solid var(--border);
    position: relative;
}
.bot-msg .bubble:hover {
    border-color: rgba(255,255,255,0.1);
}

/* Timestamp */
.msg-time {
    font-size: 0.68rem;
    color: var(--text-muted);
    margin-top: 0.25rem;
    padding: 0 0.3rem;
}
.msg-time.right { text-align: right; }

/* ═══════════════════════════════════════════════════════════════════════════
   CONFIDENCE BADGE
   ═══════════════════════════════════════════════════════════════════════════ */
.confidence-badge {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 5px 14px;
    border-radius: var(--radius-full);
    font-weight: 700;
    font-size: 0.75rem;
    letter-spacing: 0.3px;
    margin-bottom: 0.7rem;
    font-family: 'JetBrains Mono', monospace;
}
.confidence-badge.high {
    background: var(--green-bg);
    color: var(--green);
    border: 1px solid rgba(52,211,153,0.25);
    box-shadow: 0 0 12px rgba(52,211,153,0.1);
}
.confidence-badge.mid {
    background: var(--amber-bg);
    color: var(--amber);
    border: 1px solid rgba(251,191,36,0.25);
    box-shadow: 0 0 12px rgba(251,191,36,0.1);
}
.confidence-badge.low {
    background: var(--red-bg);
    color: var(--red);
    border: 1px solid rgba(248,113,113,0.25);
    box-shadow: 0 0 12px rgba(248,113,113,0.1);
}

/* Confidence bar */
.confidence-bar-wrap {
    height: 4px;
    background: rgba(255,255,255,0.06);
    border-radius: 2px;
    margin-bottom: 0.8rem;
    overflow: hidden;
}
.confidence-bar {
    height: 100%;
    border-radius: 2px;
    transition: width 1s cubic-bezier(0.16, 1, 0.3, 1);
}
.confidence-bar.high { background: var(--gradient-main); }
.confidence-bar.mid  { background: linear-gradient(90deg, var(--amber), #f59e0b); }
.confidence-bar.low  { background: linear-gradient(90deg, var(--red), #ef4444); }

/* ═══════════════════════════════════════════════════════════════════════════
   MATCHED QUESTION
   ═══════════════════════════════════════════════════════════════════════════ */
.matched-q {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    padding: 0.7rem 1rem;
    background: rgba(99,102,241,0.06);
    border-radius: var(--radius-sm);
    border-left: 3px solid var(--accent-1);
    margin-bottom: 0.7rem;
    font-size: 0.88rem;
    font-weight: 600;
    color: var(--text-accent);
    line-height: 1.4;
}

/* ═══════════════════════════════════════════════════════════════════════════
   SUGGESTION LIST (fallback)
   ═══════════════════════════════════════════════════════════════════════════ */
.suggestion-list {
    list-style: none;
    padding: 0;
    margin: 0.5rem 0 0;
}
.suggestion-list li {
    padding: 0.6rem 1rem;
    margin-bottom: 0.35rem;
    background: rgba(99,102,241,0.04);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    font-size: 0.85rem;
    color: var(--text-primary);
    transition: var(--transition);
    cursor: default;
    display: flex;
    align-items: center;
    gap: 8px;
}
.suggestion-list li:hover {
    background: rgba(99,102,241,0.08);
    border-color: var(--border-glow);
    transform: translateX(4px);
}
.suggestion-list li .dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent-2);
    flex-shrink: 0;
}

/* Answer text */
.answer-text {
    font-size: 0.9rem;
    line-height: 1.65;
    color: var(--text-primary);
}
.answer-text strong, .answer-text b {
    color: #c7d2fe;
    font-weight: 600;
}

/* Category tag */
.cat-tag {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 2px 10px;
    border-radius: var(--radius-full);
    font-size: 0.68rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-top: 0.6rem;
    background: rgba(139,92,246,0.1);
    color: var(--accent-2);
    border: 1px solid rgba(139,92,246,0.2);
}

/* ═══════════════════════════════════════════════════════════════════════════
   SIDEBAR
   ═══════════════════════════════════════════════════════════════════════════ */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0c1020 0%, #080c16 100%) !important;
    border-right: 1px solid var(--border) !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
    padding-top: 1.5rem !important;
}

.sidebar-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0.8rem 1rem;
    background: var(--gradient-subtle);
    border-radius: var(--radius-md);
    border: 1px solid var(--border);
    margin-bottom: 1rem;
}
.sidebar-header-icon {
    width: 36px;
    height: 36px;
    background: var(--gradient-main);
    border-radius: var(--radius-sm);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    flex-shrink: 0;
}
.sidebar-header h3 {
    margin: 0;
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--text-primary);
}
.sidebar-header p {
    margin: 0;
    font-size: 0.72rem;
    color: var(--text-muted);
}

.sidebar-faq-card {
    padding: 0.8rem 1rem;
    background: var(--bg-glass);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    margin-bottom: 0.5rem;
    transition: var(--transition);
}
.sidebar-faq-card:hover {
    border-color: rgba(99,102,241,0.2);
    background: var(--bg-glass-hover);
}
.sidebar-faq-card .q {
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--text-primary);
    margin-bottom: 0.35rem;
    line-height: 1.35;
}
.sidebar-faq-card .a {
    font-size: 0.78rem;
    color: var(--text-secondary);
    line-height: 1.45;
}

.sidebar-stat {
    display: flex;
    justify-content: space-between;
    padding: 0.6rem 0;
    border-bottom: 1px solid var(--border);
}
.sidebar-stat:last-child { border-bottom: none; }
.sidebar-stat .label {
    font-size: 0.75rem;
    color: var(--text-muted);
}
.sidebar-stat .value {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--text-accent);
    font-family: 'JetBrains Mono', monospace;
}

.powered-by {
    text-align: center;
    padding: 1rem 0 0.5rem;
    font-size: 0.7rem;
    color: var(--text-muted);
    letter-spacing: 0.5px;
}
.powered-by span {
    background: var(--gradient-main);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 700;
}

/* Separator */
.sep {
    height: 1px;
    background: var(--border);
    margin: 1.2rem 0;
}

/* ═══════════════════════════════════════════════════════════════════════════
   DIVIDER override
   ═══════════════════════════════════════════════════════════════════════════ */
hr {
    border: none !important;
    height: 1px !important;
    background: var(--border) !important;
    margin: 1rem 0 !important;
}

/* ═══════════════════════════════════════════════════════════════════════════
   CHAT INPUT OVERRIDE
   ═══════════════════════════════════════════════════════════════════════════ */
[data-testid="stChatInput"] {
    border-radius: var(--radius-lg) !important;
}
[data-testid="stChatInput"] textarea {
    background: var(--bg-input) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-lg) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    padding: 0.9rem 1.2rem !important;
    transition: border-color 0.3s !important;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: var(--accent-1) !important;
    box-shadow: 0 0 0 3px var(--accent-glow) !important;
}
[data-testid="stChatInput"] button {
    background: var(--gradient-main) !important;
    border: none !important;
    border-radius: var(--radius-md) !important;
}

/* ═══════════════════════════════════════════════════════════════════════════
   ANIMATIONS
   ═══════════════════════════════════════════════════════════════════════════ */
@keyframes slideUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes float {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    50%      { transform: translateY(-20px) rotate(3deg); }
}
@keyframes pulse-glow {
    0%, 100% { filter: drop-shadow(0 0 4px rgba(255,255,255,0.3)); }
    50%      { filter: drop-shadow(0 0 12px rgba(255,255,255,0.6)); }
}
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@keyframes fadeIn {
    from { opacity: 0; }
    to   { opacity: 1; }
}
@keyframes typing-dot {
    0%, 60%, 100% { opacity: 0.3; transform: translateY(0); }
    30% { opacity: 1; transform: translateY(-4px); }
}
.typing-indicator {
    display: inline-flex;
    gap: 4px;
    padding: 0.5rem 0;
}
.typing-indicator .dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent-1);
}
.typing-indicator .dot:nth-child(1) { animation: typing-dot 1.4s ease-in-out infinite 0s; }
.typing-indicator .dot:nth-child(2) { animation: typing-dot 1.4s ease-in-out infinite 0.2s; }
.typing-indicator .dot:nth-child(3) { animation: typing-dot 1.4s ease-in-out infinite 0.4s; }

/* ═══════════════════════════════════════════════════════════════════════════
   SCROLLBAR
   ═══════════════════════════════════════════════════════════════════════════ */
::-webkit-scrollbar {
    width: 6px;
}
::-webkit-scrollbar-track {
    background: transparent;
}
::-webkit-scrollbar-thumb {
    background: rgba(99,102,241,0.3);
    border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover {
    background: rgba(99,102,241,0.5);
}

/* ═══════════════════════════════════════════════════════════════════════════
   EXPANDER (sidebar)
   ═══════════════════════════════════════════════════════════════════════════ */
[data-testid="stExpander"] {
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    background: var(--bg-glass) !important;
    margin-bottom: 0.4rem !important;
}
[data-testid="stExpander"]:hover {
    border-color: rgba(99,102,241,0.2) !important;
}
[data-testid="stExpander"] summary {
    font-size: 0.85rem !important;
    font-weight: 600 !important;
}

/* Text input in sidebar */
[data-testid="stTextInput"] input {
    background: var(--bg-input) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-sm) !important;
    color: var(--text-primary) !important;
    font-size: 0.85rem !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: var(--accent-1) !important;
    box-shadow: 0 0 0 2px var(--accent-glow) !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
if "matcher" not in st.session_state:
    st.session_state.matcher = FAQMatcher()
if "messages" not in st.session_state:
    st.session_state.messages = []

matcher: FAQMatcher = st.session_state.matcher


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def get_timestamp() -> str:
    return time.strftime("%I:%M %p")


def confidence_class(pct: int) -> str:
    if pct >= 75:
        return "high"
    elif pct >= 50:
        return "mid"
    return "low"


def format_bot_html(result) -> str:
    """Build rich HTML for the bot's reply."""
    parts: list[str] = []

    if result.is_confident and result.best_faq:
        faq = result.best_faq
        pct = result.confidence_pct
        cls = confidence_class(pct)

        # Confidence badge
        icon = "✓" if pct >= 75 else ("◐" if pct >= 50 else "○")
        parts.append(f'<span class="confidence-badge {cls}">{icon} {pct}% Match</span>')

        # Confidence bar
        parts.append(f'<div class="confidence-bar-wrap"><div class="confidence-bar {cls}" style="width:{pct}%"></div></div>')

        # Matched question
        parts.append(f'<div class="matched-q">📌 {faq["question"]}</div>')

        # Answer
        parts.append(f'<div class="answer-text">{faq["answer"]}</div>')

        # Category tag
        parts.append(f'<div class="cat-tag">📂 {faq["category"]}</div>')
    else:
        parts.append(f'<div class="answer-text" style="margin-bottom:0.5rem;">{result.fallback_message}</div>')
        if result.suggestions:
            parts.append('<ul class="suggestion-list">')
            for s in result.suggestions:
                parts.append(f'<li><span class="dot"></span>{s["question"]}</li>')
            parts.append("</ul>")

    return "\n".join(parts)


def handle_query(query: str) -> None:
    """Process a user query and append to chat history."""
    ts = get_timestamp()
    st.session_state.messages.append({"role": "user", "content": query, "time": ts})
    result = matcher.match(query)
    bot_html = format_bot_html(result)
    st.session_state.messages.append({"role": "assistant", "content": bot_html, "time": ts, "result": result})


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    # Header
    st.markdown("""
    <div class="sidebar-header">
        <div class="sidebar-header-icon">📚</div>
        <div>
            <h3>Knowledge Base</h3>
            <p>Browse & search all FAQs</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Search
    search = st.text_input("🔍 Search FAQs…", key="faq_search", placeholder="Type to filter…", label_visibility="collapsed")

    # Filter FAQs
    faqs_to_show = matcher.get_all_faqs()
    if search:
        sl = search.lower()
        faqs_to_show = [
            f for f in faqs_to_show
            if sl in f["question"].lower()
            or sl in f["answer"].lower()
            or any(sl in kw.lower() for kw in f.get("keywords", []))
        ]

    # Stats
    st.markdown(f"""
    <div style="margin: 0.5rem 0 1rem;">
        <div class="sidebar-stat">
            <span class="label">Total FAQs</span>
            <span class="value">{len(matcher.get_all_faqs())}</span>
        </div>
        <div class="sidebar-stat">
            <span class="label">Categories</span>
            <span class="value">{len(matcher.get_categories())}</span>
        </div>
        <div class="sidebar-stat">
            <span class="label">Showing</span>
            <span class="value">{len(faqs_to_show)}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # FAQ list grouped by category
    if not faqs_to_show:
        st.info("No FAQs matched your search.")
    else:
        categories = sorted({f["category"] for f in faqs_to_show})
        for cat in categories:
            cat_faqs = [f for f in faqs_to_show if f["category"] == cat]
            with st.expander(f"📂 {cat}  ({len(cat_faqs)})", expanded=False):
                for faq in cat_faqs:
                    st.markdown(f"""
                    <div class="sidebar-faq-card">
                        <div class="q">💬 {faq['question']}</div>
                        <div class="a">{faq['answer'][:150]}{'…' if len(faq['answer']) > 150 else ''}</div>
                    </div>
                    """, unsafe_allow_html=True)

    # Footer
    st.markdown("""
    <div class="sep"></div>
    <div class="powered-by">
        Built with <span>TF-IDF + Cosine Similarity</span><br/>
        CloudSync Pro AI Assistant v1.0
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Main Content
# ---------------------------------------------------------------------------

# Hero banner
st.markdown("""
<div class="hero">
    <div class="hero-icon">⚡</div>
    <h1>CloudSync Pro AI Assistant</h1>
    <p>Get instant answers about accounts, security, integrations, performance, and support.</p>
    <div class="hero-badge">🟢 Online — Powered by NLP</div>
</div>
""", unsafe_allow_html=True)


# Welcome cards (show only when no messages)
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-grid">
        <div class="welcome-card">
            <span class="welcome-card-icon">🔐</span>
            <h4>Security & Privacy</h4>
            <p>Learn about encryption, 2FA, SSO, and compliance standards.</p>
        </div>
        <div class="welcome-card">
            <span class="welcome-card-icon">💳</span>
            <h4>Account & Billing</h4>
            <p>Manage plans, payments, upgrades, and subscription settings.</p>
        </div>
        <div class="welcome-card">
            <span class="welcome-card-icon">🔗</span>
            <h4>Integrations & API</h4>
            <p>Connect with Slack, Jira, GitHub, and 50+ third-party tools.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


# Suggestion pills
_SUGGESTIONS = [
    "🔑  Reset password",
    "💰  Pricing plans",
    "🔒  Data encryption",
    "🔗  REST API",
    "🛠️  Integrations",
    "📞  Contact support",
]
_SUGGESTION_QUERIES = [
    "How do I reset my password?",
    "What pricing plans are available?",
    "Is my data encrypted?",
    "Do you have a REST API?",
    "What third-party integrations are available?",
    "How do I contact customer support?",
]

st.markdown('<p class="pill-label">💡 Try asking</p>', unsafe_allow_html=True)
pill_cols = st.columns(len(_SUGGESTIONS))
for col, label, query in zip(pill_cols, _SUGGESTIONS, _SUGGESTION_QUERIES):
    with col:
        if st.button(label, key=f"pill_{query}", type="secondary"):
            handle_query(query)
            st.rerun()

st.markdown("<hr/>", unsafe_allow_html=True)


# Chat history
for msg in st.session_state.messages:
    ts = msg.get("time", "")
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="chat-wrapper">
            <div class="user-msg"><div class="bubble">{msg["content"]}</div></div>
            <div class="msg-time right">{ts}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-wrapper">
            <div class="bot-msg">
                <div class="bot-avatar">⚡</div>
                <div class="bubble">{msg["content"]}</div>
            </div>
            <div class="msg-time" style="padding-left:46px;">{ts}</div>
        </div>
        """, unsafe_allow_html=True)


# Chat input
if prompt := st.chat_input("Ask me anything about CloudSync Pro…"):
    handle_query(prompt)
    st.rerun()
