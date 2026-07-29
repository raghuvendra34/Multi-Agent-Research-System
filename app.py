import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchAI",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 2.5rem 3rem 3rem 3rem;
    max-width: 1100px;
}

/* ── Background ── */
.stApp {
    background: #0a0a0f;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3.5rem 0 2rem 0;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 2.5rem;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.3rem 0.9rem;
    border-radius: 100px;
    margin-bottom: 1.2rem;
}
.hero h1 {
    font-size: 3rem;
    font-weight: 700;
    color: #f4f4f8;
    margin: 0 0 0.6rem 0;
    letter-spacing: -0.03em;
    line-height: 1.15;
}
.hero h1 span {
    background: linear-gradient(135deg, #6366f1, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p {
    color: #6b7280;
    font-size: 1.05rem;
    font-weight: 400;
    margin: 0;
    line-height: 1.6;
}

/* ── Pipeline steps row ── */
.steps-row {
    display: flex;
    justify-content: center;
    gap: 0;
    margin-bottom: 2.5rem;
    align-items: center;
}
.step-pill {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 0.55rem 1rem;
    font-size: 0.78rem;
    color: #9ca3af;
    font-weight: 500;
}
.step-pill .dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #6366f1;
    flex-shrink: 0;
}
.step-arrow {
    color: #2d2d3f;
    font-size: 1rem;
    padding: 0 0.4rem;
}

/* ── Input area ── */
.input-label {
    font-size: 0.82rem;
    font-weight: 600;
    color: #9ca3af;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

/* ── Streamlit input overrides ── */
.stTextInput > div > div > input {
    background: #13131f !important;
    border: 1.5px solid #1e1e2e !important;
    border-radius: 10px !important;
    color: #f4f4f8 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.85rem 1.1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15) !important;
}
.stTextInput > div > div > input::placeholder {
    color: #3f3f5a !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #7c3aed 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.8rem 2.2rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.1s !important;
    letter-spacing: 0.01em !important;
    width: 100% !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Progress & status ── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366f1, #a78bfa) !important;
    border-radius: 100px !important;
}
.status-bar {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 0.9rem 1.2rem;
    margin: 0.5rem 0;
}
.status-bar .spinner {
    width: 14px;
    height: 14px;
    border: 2px solid #1e1e2e;
    border-top-color: #6366f1;
    border-radius: 50%;
    animation: spin 0.7s linear infinite;
    flex-shrink: 0;
}
.status-bar .check {
    color: #22c55e;
    font-size: 0.9rem;
}
.status-bar span {
    font-size: 0.88rem;
    color: #9ca3af;
}
@keyframes spin { to { transform: rotate(360deg); } }

/* ── Result tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    gap: 0.5rem;
    border-bottom: 1px solid #1e1e2e;
    padding-bottom: 0;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: 1px solid #1e1e2e !important;
    border-bottom: none !important;
    border-radius: 8px 8px 0 0 !important;
    color: #6b7280 !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    padding: 0.5rem 1.1rem !important;
}
.stTabs [aria-selected="true"] {
    background: #13131f !important;
    border-color: #6366f1 !important;
    color: #a78bfa !important;
}

/* ── Result panels ── */
.result-panel {
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 0 10px 10px 10px;
    padding: 1.8rem 2rem;
    margin-top: 0;
    color: #d1d5db;
    font-size: 0.93rem;
    line-height: 1.75;
    white-space: pre-wrap;
    word-break: break-word;
    font-family: 'Inter', sans-serif;
    min-height: 200px;
}
.result-panel h1, .result-panel h2, .result-panel h3 {
    color: #f4f4f8;
}

/* ── Critic score badge ── */
.score-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    background: #1a1a2e;
    border: 1px solid #2d2d4e;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    font-size: 0.85rem;
    color: #a78bfa;
    font-weight: 600;
    margin-bottom: 1rem;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: transparent !important;
    border: 1.5px solid #6366f1 !important;
    color: #a78bfa !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 0.45rem 1rem !important;
}
.stDownloadButton > button:hover {
    background: rgba(99,102,241,0.1) !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 2.5rem 0 1rem 0;
    border-top: 1px solid #1e1e2e;
    margin-top: 3rem;
    color: #3f3f5a;
    font-size: 0.78rem;
}
.footer a { color: #6366f1; text-decoration: none; }

/* ── Error box ── */
.stAlert {
    background: #1a0a0a !important;
    border: 1px solid #7f1d1d !important;
    border-radius: 10px !important;
    color: #fca5a5 !important;
}
</style>
""", unsafe_allow_html=True)


# ── Hero ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">Multi-Agent AI System</div>
    <h1>Research<span>AI</span></h1>
    <p>Enter any topic. Four specialized agents search, scrape, write, and critique — delivering a polished report in minutes.</p>
</div>
""", unsafe_allow_html=True)

# ── Pipeline steps ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="steps-row">
    <div class="step-pill"><span class="dot"></span>Search Agent</div>
    <span class="step-arrow">→</span>
    <div class="step-pill"><span class="dot"></span>Reader Agent</div>
    <span class="step-arrow">→</span>
    <div class="step-pill"><span class="dot"></span>Writer Chain</div>
    <span class="step-arrow">→</span>
    <div class="step-pill"><span class="dot"></span>Critic Chain</div>
</div>
""", unsafe_allow_html=True)


# ── Input ──────────────────────────────────────────────────────────────────────
col1, col2 = st.columns([4, 1], gap="small")

with col1:
    st.markdown('<div class="input-label">Research Topic</div>', unsafe_allow_html=True)
    topic = st.text_input(
        label="",
        placeholder="e.g.  Latest advancements in quantum computing",
        label_visibility="collapsed",
    )

with col2:
    st.markdown('<div class="input-label">&nbsp;</div>', unsafe_allow_html=True)
    run_btn = st.button("Run Research →", use_container_width=True)


# ── Pipeline execution ─────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
        st.stop()

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Step status display ────────────────────────────────────────────────────
    progress_bar = st.progress(0)
    s1 = st.empty()
    s2 = st.empty()
    s3 = st.empty()
    s4 = st.empty()

    def show_running(slot, label):
        slot.markdown(f"""
        <div class="status-bar">
            <div class="spinner"></div>
            <span>{label}</span>
        </div>""", unsafe_allow_html=True)

    def show_done(slot, label):
        slot.markdown(f"""
        <div class="status-bar">
            <span class="check">✓</span>
            <span style="color:#f4f4f8">{label}</span>
        </div>""", unsafe_allow_html=True)

    # ── Run with live status ───────────────────────────────────────────────────
    try:
        show_running(s1, "Step 1 — Search Agent is gathering information...")
        progress_bar.progress(5)

        # Monkey-patch pipeline to report progress after each step
        import pipeline as _pl
        _original = _pl.run_research_pipeline

        state = {}
        error = None

        # We'll run step-by-step manually using the pipeline internals
        from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

        # Step 1 — Search
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = search_result['messages'][-1].content
        progress_bar.progress(25)
        show_done(s1, "Step 1 — Search Agent  ·  found relevant sources")
        show_running(s2, "Step 2 — Reader Agent is scraping top resources...")

        # Step 2 — Reader
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}"
            )]
        })
        state['scraped_content'] = reader_result['messages'][-1].content
        progress_bar.progress(50)
        show_done(s2, "Step 2 — Reader Agent  ·  content scraped")
        show_running(s3, "Step 3 — Writer is drafting the report...")

        # Step 3 — Writer
        research_combined = (
            f"SEARCH RESULTS:\n{state['search_results']}\n\n"
            f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
        )
        state["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined,
        })
        progress_bar.progress(75)
        show_done(s3, "Step 3 — Writer Chain  ·  report drafted")
        show_running(s4, "Step 4 — Critic is reviewing the report...")

        # Step 4 — Critic
        state["feedback"] = critic_chain.invoke({"report": state["report"]})
        progress_bar.progress(100)
        show_done(s4, "Step 4 — Critic Chain  ·  review complete")
        time.sleep(0.3)

    except Exception as e:
        error = str(e).lower()

        if (
            "429" in error
            or "rate_limit" in error
            or "quota" in error
            or "tokens per day" in error
            or "resourceexhausted" in error
            or "limit reached" in error
        ):

            st.error("⚠️ API Token Limit Exceeded")

            st.markdown("""
### Live Demo Temporarily Unavailable

This application uses a **free AI API** for report generation.

The API provider has temporarily exhausted today's free token quota.

## 🎥 Watch Complete Project Demonstration

You can still see the full working project here:
""")

            st.link_button(
                "▶️ Watch Demo Video",
                "https://drive.google.com/drive/folders/1tqySos9rIAww6SuiuM2hV6D8UO-9ypQQ?usp=drive_link",
                use_container_width=True
            )

            st.info("""
**The demo video includes:**

✅ Search Agent

✅ Reader Agent

✅ Writer Chain

✅ Critic Chain

✅ Complete Report Generation

✅ Download Feature
""")

            st.stop()

        else:
            st.exception(e)
            st.stop()

    # ── Results ────────────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f"### Results for &nbsp;`{topic}`", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs([
        "📄  Report", "🔎  Search Results", "🌐  Scraped Content", "⭐  Critic Review"
    ])

    with tab1:
        st.markdown(f'<div class="result-panel">{state["report"]}</div>', unsafe_allow_html=True)
        st.download_button(
            label="⬇  Download Report (.md)",
            data=state["report"],
            file_name=f"report_{topic[:30].replace(' ','_')}.md",
            mime="text/markdown",
        )

    with tab2:
        st.markdown(
            f'<div class="result-panel">{state["search_results"]}</div>',
            unsafe_allow_html=True
        )

    with tab3:
        st.markdown(
            f'<div class="result-panel">{state["scraped_content"]}</div>',
            unsafe_allow_html=True
        )

    with tab4:
        # Try to surface the rating prominently
        feedback = state["feedback"]
        rating_line = next(
            (l for l in feedback.splitlines() if "rating" in l.lower()), None
        )
        if rating_line:
            st.markdown(
                f'<div class="score-badge">🏅 {rating_line.strip()}</div>',
                unsafe_allow_html=True
            )
        st.markdown(f'<div class="result-panel">{feedback}</div>', unsafe_allow_html=True)


# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with LangChain · OpenRouter · Streamlit &nbsp;·&nbsp;
    <a href="https://github.com/raghuvendra34" target="_blank">github.com/raghuvendra34</a>
</div>
""", unsafe_allow_html=True)