from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_classic import hub
import streamlit as st

# Step 1 Import/ Make Tools
from tools import *

# Step - 2 Pull the React Prompt from the Langchain Hub
prompt = hub.pull("hwchase17/openai-tools-agent")

# Step - 3 Create the React Agent Manually with the pulled Prompt
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash")

agent = create_tool_calling_agent(
    llm=llm,
    tools=[search_tool,get_weather_data,convert_currency,wikipedia,calculator],
    prompt=prompt
)

# Step - 4 Wrap it with AgentExecutor
agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool,get_weather_data,convert_currency,wikipedia,calculator],
    verbose=True,
    handle_parsing_errors=True
)

# Step - 5 Invoke


# 1. Page Configuration
st.set_page_config(
    page_title="IntelliBot",
    page_icon="🤖",
    layout="centered"
)

# 2. Custom CSS — Cyberpunk Terminal Aesthetic (High Visibility)
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;600;700&display=swap');

    /* ── Root Variables ────────────────────────── */
    :root {
        --acid:    #00ffe7;
        --acid2:   #ff4d8f;
        --dark:    #060912;
        --surface: #0d1a2e;
        --panel:   #0e1f35;
        --border:  rgba(0, 255, 231, 0.35);
        --glow:    0 0 22px rgba(0,255,231,0.5);
        --glow2:   0 0 22px rgba(255,77,143,0.5);
        --text:    #eaf4ff;
        --muted:   #94b8d8;
    }

    /* ── Global Reset ──────────────────────────── */
    html, body, [class*="css"] {
        font-family: 'Rajdhani', sans-serif;
        background-color: var(--dark) !important;
        color: var(--text) !important;
    }

    .stApp {
        background: var(--dark) !important;
        background-image:
            radial-gradient(ellipse 80% 55% at 50% -10%, rgba(0,255,231,0.10) 0%, transparent 70%),
            repeating-linear-gradient(
                0deg,
                transparent,
                transparent 39px,
                rgba(0,255,231,0.04) 39px,
                rgba(0,255,231,0.04) 40px
            ),
            repeating-linear-gradient(
                90deg,
                transparent,
                transparent 39px,
                rgba(0,255,231,0.04) 39px,
                rgba(0,255,231,0.04) 40px
            ) !important;
        min-height: 100vh;
    }

    /* ── Scanline Overlay (lighter for readability) */
    .stApp::before {
        content: '';
        position: fixed;
        inset: 0;
        background: repeating-linear-gradient(
            to bottom,
            transparent 0px,
            transparent 3px,
            rgba(0,0,0,0.04) 3px,
            rgba(0,0,0,0.04) 4px
        );
        pointer-events: none;
        z-index: 9999;
    }

    /* ── Hide default Streamlit chrome ────────── */
    #MainMenu, footer, header { visibility: hidden; }

    /* ── Hero Header ───────────────────────────── */
    .hero-wrap {
        text-align: center;
        padding: 2.5rem 0 1.5rem;
        position: relative;
    }

    .hero-eyebrow {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.82rem;
        letter-spacing: 0.30rem;
        color: var(--acid2);
        text-transform: uppercase;
        margin-bottom: 0.7rem;
        animation: blink-bar 1.4s step-end infinite;
        text-shadow: 0 0 10px var(--acid2);
    }
    @keyframes blink-bar {
        0%, 100% { opacity: 1; }
        50%       { opacity: 0.4; }
    }

    .hero-title {
        font-family: 'Orbitron', sans-serif;
        font-weight: 900;
        font-size: clamp(2.2rem, 6.5vw, 3.8rem);
        line-height: 1.1;
        color: #ffffff;
        text-shadow:
            0 0 8px var(--acid),
            0 0 28px rgba(0,255,231,0.55),
            0 0 70px rgba(0,255,231,0.20);
        letter-spacing: 0.06em;
        margin: 0 0 0.5rem;
    }

    .hero-title span {
        color: var(--acid);
        text-shadow:
            0 0 10px var(--acid),
            0 0 35px rgba(0,255,231,0.7);
    }

    .hero-sub {
    font-size: 1.15rem;
    color: var(--muted);
    font-weight: 600;
    letter-spacing: 0.04em;
    max-width: 700px;
    margin: 0 auto 2rem auto;
    line-height: 1.8;
    text-align: center;
    display: flex;
    justify-content: center;
    }

    /* ── Status Dot ─────────────────────────────── */
    .status-line {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.82rem;
        color: var(--acid);
        margin-bottom: 2.5rem;
        text-shadow: 0 0 8px rgba(0,255,231,0.5);
        letter-spacing: 0.08em;
    }
    .status-dot {
        width: 9px; height: 9px;
        border-radius: 50%;
        background: var(--acid);
        box-shadow: 0 0 10px var(--acid), 0 0 20px var(--acid);
        animation: pulse-dot 1.8s ease-in-out infinite;
    }
    @keyframes pulse-dot {
        0%, 100% { transform: scale(1);   opacity: 1; }
        50%       { transform: scale(1.6); opacity: 0.6; }
    }

    /* ── Tool Grid ──────────────────────────────── */
    .tools-grid {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 12px;
        max-width: 700px;
        margin: 0 auto 2.8rem;
    }
    .tool-card {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 10px;
        padding: 16px 8px;
        text-align: center;
        transition: all 0.25s ease;
        cursor: default;
        position: relative;
        overflow: hidden;
    }
    .tool-card::after {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, rgba(0,255,231,0.08) 0%, transparent 60%);
        opacity: 0;
        transition: opacity 0.25s;
    }
    .tool-card:hover {
        border-color: var(--acid);
        box-shadow: var(--glow);
        transform: translateY(-2px);
    }
    .tool-card:hover::after { opacity: 1; }
    .tool-icon { font-size: 1.5rem; display: block; margin-bottom: 7px; }
    .tool-name {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.65rem;
        color: var(--acid);
        letter-spacing: 0.06em;
        text-transform: uppercase;
        text-shadow: 0 0 6px rgba(0,255,231,0.5);
    }

    /* ── Section label ──────────────────────────── */
    .input-label {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.82rem;
        color: var(--acid2);
        letter-spacing: 0.20rem;
        text-transform: uppercase;
        margin-bottom: 10px;
        text-shadow: 0 0 8px var(--acid2);
    }

    /* ── Streamlit Input ────────────────────────── */
    div[data-baseweb="input"] > div {
        background: var(--panel) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        transition: border-color 0.2s, box-shadow 0.2s;
    }
    div[data-baseweb="input"] > div:focus-within {
        border-color: var(--acid) !important;
        box-shadow: var(--glow) !important;
    }
    div[data-baseweb="input"] input {
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1.12rem !important;
        font-weight: 600 !important;
        color: #ffffff !important;
        background: transparent !important;
        letter-spacing: 0.02em;
    }
    div[data-baseweb="input"] input::placeholder {
        color: var(--muted) !important;
        font-weight: 400 !important;
    }

    /* ── Run Button ─────────────────────────────── */
    div.stButton > button {
        width: 100%;
        margin-top: 16px;
        background: transparent !important;
        border: 2px solid var(--acid) !important;
        border-radius: 10px !important;
        color: var(--acid) !important;
        font-family: 'Orbitron', sans-serif !important;
        font-size: 0.85rem !important;
        font-weight: 700 !important;
        letter-spacing: 0.20em !important;
        text-transform: uppercase !important;
        padding: 15px  !important;
        position: relative;
        overflow: hidden;
        transition: all 0.28s ease !important;
        box-shadow: var(--glow), inset 0 0 20px rgba(0,255,231,0.05) !important;
        text-shadow: 0 0 10px var(--acid) !important;
    }
    div.stButton > button::before {
        content: '';
        position: absolute;
        inset: 0;
        background: linear-gradient(135deg, var(--acid) 0%, #00c9b0 100%);
        opacity: 0;
        transition: opacity 0.28s;
    }
    div.stButton > button:hover {
        color: var(--dark) !important;
        text-shadow: none !important;
        box-shadow: 0 0 40px rgba(0,255,231,0.7) !important;
        transform: translateY(-1px);
    }
    div.stButton > button:hover::before { opacity: 1; }
    div.stButton > button > div { position: relative; z-index: 1; }

    /* ── Response Card ──────────────────────────── */
    .response-wrap {
        margin-top: 2.2rem;
        position: relative;
    }
    .response-card {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 12px;
        padding: 30px 34px;
        position: relative;
        overflow: hidden;
        animation: card-in 0.4s ease both;
        box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    }
    @keyframes card-in {
        from { opacity: 0; transform: translateY(14px); }
        to   { opacity: 1; transform: translateY(0); }
    }
    .response-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0;
        width: 4px; height: 100%;
        background: linear-gradient(to bottom, var(--acid), var(--acid2));
        border-radius: 4px 0 0 4px;
    }
    .response-card::after {
        content: '';
        position: absolute;
        top: -40%; right: -10%;
        width: 300px; height: 300px;
        background: radial-gradient(circle, rgba(0,255,231,0.06) 0%, transparent 70%);
        pointer-events: none;
    }
    .response-tag {
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.76rem;
        color: var(--acid);
        letter-spacing: 0.25rem;
        text-transform: uppercase;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 10px;
        text-shadow: 0 0 8px rgba(0,255,231,0.6);
    }
    .response-tag::after {
        content: '';
        flex: 1;
        height: 1px;
        background: linear-gradient(to right, var(--border), transparent);
    }
    .response-body {
        font-size: 1.12rem;
        font-weight: 600;
        color: #eaf4ff;
        line-height: 1.85;
        letter-spacing: 0.01em;
    }

    /* ── Divider ────────────────────────────────── */
    hr {
        border: none;
        border-top: 1px solid rgba(0,255,231,0.12) !important;
        margin: 2rem 0;
    }

    /* ── Spinner override ───────────────────────── */
    .stSpinner > div { border-top-color: var(--acid) !important; }
    .stSpinner p {
        color: var(--muted) !important;
        font-family: 'Share Tech Mono', monospace !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.1em;
    }

    /* ── Warning / Error ────────────────────────── */
    .stAlert {
        border-radius: 10px !important;
        font-family: 'Rajdhani', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    div[data-testid="stAlert"] p {
        font-size: 1rem !important;
        font-weight: 600 !important;
        color: #ffd0de !important;
    }

    /* ── Footer ─────────────────────────────────── */
    .footer-line {
        text-align: center;
        font-family: 'Share Tech Mono', monospace;
        font-size: 0.70rem;
        color: var(--muted);
        letter-spacing: 0.15rem;
        margin-top: 3.5rem;
        padding-top: 1.4rem;
        border-top: 1px solid rgba(0,255,231,0.10);
        text-shadow: 0 0 6px rgba(0,255,231,0.2);
    }
    </style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-eyebrow"> Autonomous Intelligence System</div>
    <h1 class="hero-title">INTELLI<span>BOT</span></h1>
    <p class="hero-sub">
        IntelliBot autonomously reasons across live web search, weather intelligence,
    currency markets, knowledge systems, and real-time computation.
    </p>
    <div class="status-line">
        <span class="status-dot"></span>
        ALL SYSTEMS OPERATIONAL &nbsp;·&nbsp; 5 TOOLS ACTIVE
    </div>
</div>
""", unsafe_allow_html=True)

# ── Tool Grid ─────────────────────────────────────
st.markdown("""
<div class="tools-grid">
    <div class="tool-card">
        <span class="tool-icon">🔍</span>
        <span class="tool-name">DuckDuckGo Search</span>
    </div>
    <div class="tool-card">
        <span class="tool-icon">🌤️</span>
        <span class="tool-name">Weather</span>
    </div>
    <div class="tool-card">
        <span class="tool-icon">💱</span>
        <span class="tool-name">Currency Convertor</span>
    </div>
    <div class="tool-card">
        <span class="tool-icon">📚</span>
        <span class="tool-name">Wikipedia Search</span>
    </div>
    <div class="tool-card">
        <span class="tool-icon">🧮</span>
        <span class="tool-name">Calculator</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────
st.markdown("<div class='input-label'>▸ ENTER YOUR QUERY </div>", unsafe_allow_html=True)
query = st.text_input(
    label="query",
    label_visibility="collapsed",
    placeholder="Ask about weather, currency, web search, calculations, or knowledge"
)

# ── Trigger ───────────────────────────────────────
if st.button("PROCESS QUERY"):
    if query:
        with st.spinner("IntelliBot reasoning across tools…"):
            try:
                response = agent_executor.invoke({"input": query})

                st.markdown(f"""
                <div class="response-wrap">
                    <div class="response-card">
                        <div class="response-tag">✦ IntelliBot Output</div>
                        <div class="response-body">{response['output'][0]['text']}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"Execution error: {e}")
    else:
        st.warning("⚠ Enter a query to activate IntelliBot.")

# ── Footer ────────────────────────────────────────
st.markdown("""
<div class="footer-line">
    INTELLIBOT &nbsp;·&nbsp; POWERED BY GEMINI + LANGCHAIN &nbsp;
</div>
""", unsafe_allow_html=True)