import streamlit as st
from agents import (
    build_scrape_agent,
    build_search_agent,
    writer_chain,
    critic_chain,
)

# -----------------------------
# Page Config (must be first)
# -----------------------------
st.set_page_config(
    page_title="Deep Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:ital,wght@0,300;0,400;1,300&display=swap');

/* ── Root & Background ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0a0a0f;
    color: #e8e6f0;
    font-family: 'DM Mono', monospace;
}

[data-testid="stAppViewContainer"] > .main {
    background: #0a0a0f;
}

/* Animated grid background */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
        linear-gradient(rgba(99,102,241,0.05) 1px, transparent 1px),
        linear-gradient(90deg, rgba(99,102,241,0.05) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f1a !important;
    border-right: 1px solid rgba(99,102,241,0.2);
}

[data-testid="stSidebar"] * {
    font-family: 'DM Mono', monospace !important;
    color: #c4c2d4 !important;
}

.sidebar-logo {
    font-family: 'Syne', sans-serif !important;
    font-size: 1.5rem;
    font-weight: 800;
    color: #fff !important;
    letter-spacing: -0.5px;
    line-height: 1.2;
    margin-bottom: 0.25rem;
}

.sidebar-logo span {
    color: #6366f1;
}

.sidebar-tag {
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    color: #6366f1 !important;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
    display: block;
}

.pipeline-step {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    padding: 0.6rem 0;
    border-bottom: 1px solid rgba(99,102,241,0.1);
}

.step-num {
    background: rgba(99,102,241,0.15);
    color: #818cf8 !important;
    border-radius: 4px;
    width: 22px;
    height: 22px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.65rem;
    font-weight: 600;
    flex-shrink: 0;
    margin-top: 2px;
}

.step-label {
    font-size: 0.78rem;
    color: #c4c2d4 !important;
    line-height: 1.4;
}

.step-desc {
    font-size: 0.65rem;
    color: #6b6880 !important;
    margin-top: 2px;
}

/* ── Main Title ── */
.hero-section {
    padding: 2rem 0 1.5rem;
    position: relative;
}

.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    color: #6366f1;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 4vw, 3.5rem);
    font-weight: 800;
    color: #fff;
    line-height: 1.1;
    margin: 0;
    letter-spacing: -1px;
}

.hero-title em {
    font-style: normal;
    color: #6366f1;
}

.hero-sub {
    font-size: 0.82rem;
    color: #6b6880;
    margin-top: 0.75rem;
    line-height: 1.6;
    max-width: 560px;
}

/* ── Input Area ── */
.input-wrapper {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(99,102,241,0.25);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 1.5rem 0;
    position: relative;
    transition: border-color 0.3s;
}

.input-wrapper:hover {
    border-color: rgba(99,102,241,0.45);
}

.input-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    color: #6366f1;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
    display: block;
}

/* Streamlit input override */
[data-testid="stTextInput"] input {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
    border-radius: 8px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.9rem !important;
    padding: 0.75rem 1rem !important;
    transition: all 0.2s !important;
}

[data-testid="stTextInput"] input:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15) !important;
    outline: none !important;
}

[data-testid="stTextInput"] input::placeholder {
    color: #4a4860 !important;
}

[data-testid="stTextInput"] label {
    font-family: 'DM Mono', monospace !important;
    font-size: 0.7rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: #6366f1 !important;
}

/* ── Run Button ── */
[data-testid="stButton"] > button {
    background: #6366f1 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.05em !important;
    padding: 0.75rem 2rem !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
    position: relative;
    overflow: hidden;
}

[data-testid="stButton"] > button:hover {
    background: #4f46e5 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 25px rgba(99,102,241,0.4) !important;
}

[data-testid="stButton"] > button:active {
    transform: translateY(0) !important;
}

/* ── Step Result Cards ── */
.result-card {
    background: rgba(255,255,255,0.025);
    border: 1px solid rgba(99,102,241,0.15);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 1rem 0;
    position: relative;
    overflow: hidden;
}

.result-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 3px; height: 100%;
    background: linear-gradient(180deg, #6366f1, #818cf8);
    border-radius: 2px 0 0 2px;
}

.result-card-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 1rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid rgba(99,102,241,0.1);
}

.result-card-icon {
    font-size: 1.1rem;
}

.result-card-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #fff;
    margin: 0;
}

.result-card-badge {
    margin-left: auto;
    background: rgba(99,102,241,0.15);
    color: #818cf8;
    font-size: 0.6rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.2rem 0.6rem;
    border-radius: 4px;
    border: 1px solid rgba(99,102,241,0.2);
}

/* ── Subheader Override ── */
h3 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    color: #fff !important;
    font-size: 1.1rem !important;
    letter-spacing: -0.3px !important;
    margin-top: 1.5rem !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] {
    color: #6366f1 !important;
}

/* ── Success / Warning / Error ── */
[data-testid="stAlert"] {
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.82rem !important;
    border: none !important;
}

/* ── Download Button ── */
[data-testid="stDownloadButton"] > button {
    background: transparent !important;
    border: 1px solid rgba(99,102,241,0.4) !important;
    color: #818cf8 !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.08em !important;
    transition: all 0.2s !important;
}

[data-testid="stDownloadButton"] > button:hover {
    background: rgba(99,102,241,0.1) !important;
    border-color: #6366f1 !important;
    color: #fff !important;
}

/* ── Progress / Divider ── */
hr {
    border-color: rgba(99,102,241,0.15) !important;
    margin: 1.5rem 0 !important;
}

/* ── Info box in sidebar ── */
[data-testid="stInfo"] {
    background: rgba(99,102,241,0.08) !important;
    border: 1px solid rgba(99,102,241,0.2) !important;
    border-radius: 8px !important;
    color: #c4c2d4 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
}

/* Status pill */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(16, 185, 129, 0.1);
    border: 1px solid rgba(16, 185, 129, 0.25);
    color: #34d399;
    font-size: 0.65rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 0.3rem 0.8rem;
    border-radius: 100px;
    font-family: 'DM Mono', monospace;
    margin-top: 0.5rem;
}

.status-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #34d399;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# Research Pipeline Function
# -----------------------------
def step_card(icon, title, badge, content):
    st.markdown(f"""
    <div class="result-card">
        <div class="result-card-header">
            <span class="result-card-icon">{icon}</span>
            <span class="result-card-title">{title}</span>
            <span class="result-card-badge">{badge}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.write(content)


def run_research_pipeline(topic: str):
    state = {}

    # Progress tracker
    progress = st.progress(0, text="Initializing pipeline...")

    # ── Step 1: Search ──
    search_agent = build_search_agent()
    with st.spinner("🔎 Search Agent scanning the web..."):
        search_result = search_agent.invoke({
            "messages": [{
                "role": "user",
                "content": f"find recent and reliable information on the topic: {topic}",
            }]
        })
        state["search_result"] = search_result["messages"][-1].content
    progress.progress(25, text="Search complete — scraping sources...")

    with st.expander("**🔎 Step 1 — Search Results**", expanded=False):
        st.markdown(f'<div class="result-card-badge" style="display:inline-block;margin-bottom:0.75rem">Web Search</div>', unsafe_allow_html=True)
        st.write(state["search_result"])

    # ── Step 2: Scrape ──
    scrape_agent = build_scrape_agent()
    with st.spinner("🌐 Scrape Agent extracting content from sources..."):
        scrape_result = scrape_agent.invoke({
            "messages": [{
                "role": "user",
                "content": (
                    f"based on following {topic} pick most reliable urls "
                    f"and scrape information from the following URLs: "
                    f"{state['search_result'][:800]}"
                ),
            }]
        })
        state["scrape_result"] = scrape_result["messages"][-1].content
    progress.progress(50, text="Scraping done — generating report...")

    with st.expander("**🌐 Step 2 — Scraped Information**", expanded=False):
        st.markdown(f'<div class="result-card-badge" style="display:inline-block;margin-bottom:0.75rem">URL Scraper</div>', unsafe_allow_html=True)
        st.write(state["scrape_result"])

    # ── Step 3: Writer ──
    with st.spinner("✍️ Writer drafting the research report..."):
        writer_result = writer_chain.invoke({
            "topic": topic,
            "research": state["scrape_result"],
        })
        state["writer_result"] = writer_result
    progress.progress(75, text="Report written — running critic review...")

    with st.expander("**✍️ Step 3 — Generated Report**", expanded=True):
        st.markdown(f'<div class="result-card-badge" style="display:inline-block;margin-bottom:0.75rem">Writer Chain</div>', unsafe_allow_html=True)
        st.write(state["writer_result"])

    # ── Step 4: Critic ──
    with st.spinner("🧠 Critic reviewing and scoring the report..."):
        critic_result = critic_chain.invoke({
            "report": state["writer_result"]
        })
        state["critic_result"] = critic_result
    progress.progress(100, text="Pipeline complete!")

    with st.expander("**🧠 Step 4 — Critic Review**", expanded=True):
        st.markdown(f'<div class="result-card-badge" style="display:inline-block;margin-bottom:0.75rem">Critic Chain</div>', unsafe_allow_html=True)
        st.write(state["critic_result"])

    return state


# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">Deep<span>Research</span></div>
    <span class="sidebar-tag">AI Research Pipeline</span>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div style="font-size:0.65rem;letter-spacing:0.12em;text-transform:uppercase;color:#6366f1;margin-bottom:0.75rem">Pipeline Steps</div>
    <div class="pipeline-step">
        <div class="step-num">01</div>
        <div>
            <div class="step-label">Web Search</div>
            <div class="step-desc">Finds recent, reliable sources across the web</div>
        </div>
    </div>
    <div class="pipeline-step">
        <div class="step-num">02</div>
        <div>
            <div class="step-label">URL Scraping</div>
            <div class="step-desc">Extracts raw content from top URLs</div>
        </div>
    </div>
    <div class="pipeline-step">
        <div class="step-num">03</div>
        <div>
            <div class="step-label">Report Writing</div>
            <div class="step-desc">Synthesizes data into a structured report</div>
        </div>
    </div>
    <div class="pipeline-step">
        <div class="step-num">04</div>
        <div>
            <div class="step-label">Critic Review</div>
            <div class="step-desc">Evaluates accuracy, depth & quality</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.65rem;color:#4a4860;letter-spacing:0.05em;line-height:1.6;">
        Built with LangChain + Streamlit<br>
        Powered by Claude / OpenAI
    </div>
    """, unsafe_allow_html=True)


# -----------------------------
# Main UI
# -----------------------------
st.markdown("""
<div class="hero-section">
    <div class="hero-eyebrow">// AI-Powered</div>
    <h1 class="hero-title">Deep Research<br><em>Assistant</em></h1>
    <p class="hero-sub">
        Enter any topic and our four-stage AI pipeline will search the web,
        scrape sources, write a report, and critically review it — automatically.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Input
research_topic = st.text_input(
    "RESEARCH TOPIC",
    placeholder="e.g. Future of AI in Healthcare, Climate Change solutions...",
)

col1, col2 = st.columns([2, 5])
with col1:
    run_clicked = st.button("🚀 Run Pipeline", use_container_width=True)
with col2:
    if research_topic.strip():
        st.markdown(f"""
        <div style="padding-top:0.6rem;">
            <div class="status-pill">
                <div class="status-dot"></div>
                Ready — "{research_topic[:40]}{'...' if len(research_topic) > 40 else ''}"
            </div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# Run
if run_clicked:
    if not research_topic.strip():
        st.warning("⚠️ Please enter a research topic before running.")
    else:
        try:
            final_state = run_research_pipeline(research_topic)

            st.markdown("---")
            st.success("✅ Pipeline completed successfully!")

            col_dl1, col_dl2 = st.columns([2, 5])
            with col_dl1:
                st.download_button(
                    label="📥 Download Report (.txt)",
                    data=final_state["writer_result"],
                    file_name=f"research_{research_topic[:30].replace(' ', '_')}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        except Exception as e:
            st.error(f"❌ Pipeline error: {str(e)}")