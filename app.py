import streamlit as st
from main import ask, MODELS

st.set_page_config(
    page_title="Multi-Model Comparison Tool",
    page_icon="⚡",
    layout="wide",
)

# ── Per-model color palette ───────────────────────────────────────────────────
MODEL_STYLES = {
    "meta-llama/llama-3.1-8b-instruct": {
        "gradient": "linear-gradient(135deg, #f97316, #ea580c)",
        "glow":     "rgba(249,115,22,0.35)",
        "border":   "#f97316",
        "accent":   "#fb923c",
        "icon":     "🦙",
        "label":    "Llama 3.1 8B",
    },
    "qwen/qwen-2.5-7b-instruct": {
        "gradient": "linear-gradient(135deg, #06b6d4, #0891b2)",
        "glow":     "rgba(6,182,212,0.35)",
        "border":   "#06b6d4",
        "accent":   "#22d3ee",
        "icon":     "🌊",
        "label":    "Qwen 2.5 7B",
    },
    "qwen/qwen-2.5-72b-instruct": {
        "gradient": "linear-gradient(135deg, #a855f7, #7c3aed)",
        "glow":     "rgba(168,85,247,0.35)",
        "border":   "#a855f7",
        "accent":   "#c084fc",
        "icon":     "🔮",
        "label":    "Qwen 2.5 72B",
    },
    "google/gemini-2.5-flash-lite": {
        "gradient": "linear-gradient(135deg, #10b981, #059669)",
        "glow":     "rgba(16,185,129,0.35)",
        "border":   "#10b981",
        "accent":   "#34d399",
        "icon":     "✨",
        "label":    "Gemini 2.5 Flash Lite",
    },
}

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

* { font-family: 'Inter', sans-serif; }

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at top, #1a0533 0%, #0a0a1a 50%, #001a0a 100%);
    min-height: 100vh;
}
[data-testid="stHeader"]        { background: transparent; }
[data-testid="stMain"]          { padding-top: 0; }
.block-container                { padding-top: 1rem !important; max-width: 1400px; }

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 2.8rem 0 2rem;
}
.hero h1 {
    font-size: 3rem;
    font-weight: 800;
    background: linear-gradient(90deg, #f97316, #a855f7, #06b6d4, #10b981);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-size: 200%;
    animation: shimmer 4s linear infinite;
    margin-bottom: 0.4rem;
    letter-spacing: -0.02em;
}
@keyframes shimmer {
    0%   { background-position: 0% center; }
    100% { background-position: 200% center; }
}
.hero p { color: #64748b; font-size: 1rem; }

/* ── Input panel ── */
.input-panel {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 2rem 2.2rem 1.6rem;
    backdrop-filter: blur(16px);
    margin-bottom: 2rem;
}
.section-label {
    color: #64748b;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.6rem;
}

/* ── Model selector cards ── */
.model-selector-row { display: flex; gap: 0.75rem; margin-bottom: 1.4rem; flex-wrap: wrap; }
.model-pill {
    display: flex; align-items: center; gap: 0.5rem;
    border-radius: 50px;
    padding: 0.45rem 1rem;
    font-size: 0.8rem;
    font-weight: 600;
    cursor: pointer;
    border: 2px solid transparent;
    transition: all 0.2s;
    white-space: nowrap;
}

/* ── Result cards ── */
.result-card {
    border-radius: 18px;
    padding: 0;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
    background: rgba(255,255,255,0.03);
    backdrop-filter: blur(12px);
    margin-bottom: 0.5rem;
}
.card-header {
    padding: 1rem 1.2rem 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.65rem;
}
.card-icon {
    font-size: 1.4rem;
    line-height: 1;
}
.card-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: #f1f5f9;
}
.card-id {
    font-size: 0.65rem;
    color: rgba(255,255,255,0.35);
    word-break: break-all;
    margin-top: 0.1rem;
}
.card-body {
    padding: 0 1.2rem 1.2rem;
}
.answer-bubble {
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 0.9rem 1rem;
    color: #cbd5e1;
    font-size: 0.88rem;
    line-height: 1.7;
    margin-bottom: 1rem;
    min-height: 80px;
}
.error-bubble {
    background: rgba(248,113,113,0.08);
    border: 1px solid rgba(248,113,113,0.25);
    border-radius: 12px;
    padding: 0.9rem 1rem;
    color: #f87171;
    font-size: 0.85rem;
    margin-bottom: 1rem;
}
.metrics-row { display: flex; gap: 0.6rem; }
.metric-chip {
    flex: 1;
    border-radius: 12px;
    padding: 0.65rem 0.5rem;
    text-align: center;
    background: rgba(255,255,255,0.06);
}
.chip-label {
    font-size: 0.62rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #475569;
    margin-bottom: 0.2rem;
}
.chip-value {
    font-size: 1rem;
    font-weight: 700;
    color: #f1f5f9;
}

/* ── Streamlit overrides ── */
[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
    font-size: 0.95rem !important;
}
[data-testid="stTextArea"] textarea:focus {
    border-color: rgba(168,85,247,0.5) !important;
    box-shadow: 0 0 0 3px rgba(168,85,247,0.15) !important;
}
div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 12px !important;
    color: #e2e8f0 !important;
}
label { color: #64748b !important; font-size: 0.8rem !important; font-weight: 600 !important; }
.stButton > button {
    border-radius: 12px !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    padding: 0.65rem 1.5rem !important;
    transition: all 0.2s !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #7c3aed, #a855f7) !important;
    border: none !important;
    box-shadow: 0 4px 20px rgba(168,85,247,0.4) !important;
}
.stButton > button[kind="primary"]:hover {
    box-shadow: 0 6px 28px rgba(168,85,247,0.6) !important;
    transform: translateY(-1px);
}
.disclaimer { text-align: center; color: #334155; font-size: 0.72rem; margin-top: 1.5rem; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>⚡ Multi-Model Comparison</h1>
  <p>Ask one question · four LLMs · instant side-by-side results</p>
</div>
""", unsafe_allow_html=True)

# ── Input panel ───────────────────────────────────────────────────────────────
st.markdown('<div class="input-panel">', unsafe_allow_html=True)

question = st.text_area(
    "YOUR QUESTION",
    placeholder="e.g. Explain quantum entanglement in simple terms.",
    height=90,
)

# Model dropdown selection
st.markdown('<div class="section-label">Select models to compare</div>', unsafe_allow_html=True)
selected_models = st.multiselect(
    label="models",
    options=MODELS,
    default=MODELS,
    format_func=lambda m: f"{MODEL_STYLES[m]['icon']}  {MODEL_STYLES[m]['label']}",
    label_visibility="collapsed",
)

# Coloured preview pills for the selected models
if selected_models:
    pills_html = '<div class="model-selector-row">'
    for m in selected_models:
        s = MODEL_STYLES[m]
        pills_html += (
            f'<div class="model-pill" '
            f'style="background:{s["gradient"]};box-shadow:0 0 12px {s["glow"]}">'
            f'{s["icon"]} {s["label"]}</div>'
        )
    pills_html += "</div>"
    st.markdown(pills_html, unsafe_allow_html=True)

run = st.button(
    "⚡  Run Comparison",
    type="primary",
    use_container_width=True,
    disabled=st.session_state.get("running", False),
)

st.markdown("</div>", unsafe_allow_html=True)

# ── Run logic ─────────────────────────────────────────────────────────────────
if run:
    if not question.strip():
        st.warning("Please enter a question before comparing.")
    elif not selected_models:
        st.warning("Please select at least one model.")
    else:
        st.session_state["running"] = True
        results = []
        with st.spinner("Querying models…"):
            for model in selected_models:
                try:
                    r = ask(question, model)
                    results.append({"model": model, "error": None, **r})
                except Exception as e:
                    results.append({
                        "model": model,
                        "error": str(e),
                        "answer": None,
                        "latency": None,
                        "cost": None,
                    })
        st.session_state["results"] = results
        st.session_state["running"] = False

# ── Results ───────────────────────────────────────────────────────────────────
if "results" in st.session_state:
    results = st.session_state["results"]
    cols = st.columns(len(results), gap="medium")

    for col, r in zip(cols, results):
        s = MODEL_STYLES.get(r["model"], {
            "gradient": "linear-gradient(135deg,#475569,#334155)",
            "glow": "rgba(71,85,105,0.3)",
            "border": "#475569",
            "accent": "#94a3b8",
            "icon": "🤖",
            "label": r["model"].split("/")[-1],
        })
        with col:
            header_html = f"""
            <div class="result-card" style="border-top:3px solid {s['border']};
                 box-shadow:0 0 30px {s['glow']}">
              <div class="card-header"
                   style="background:linear-gradient(135deg,{s['glow']},transparent)">
                <span class="card-icon">{s['icon']}</span>
                <div>
                  <div class="card-title">{s['label']}</div>
                  <div class="card-id">{r['model']}</div>
                </div>
              </div>
              <div class="card-body">
            """
            if r["error"]:
                header_html += f'<div class="error-bubble">⚠ {r["error"]}</div>'
            else:
                answer = r["answer"].strip().replace("<", "&lt;").replace(">", "&gt;")
                header_html += f"""
                <div class="answer-bubble">{answer}</div>
                <div class="metrics-row">
                  <div class="metric-chip" style="border:1px solid {s['border']}22">
                    <div class="chip-label">Latency</div>
                    <div class="chip-value" style="color:{s['accent']}">{r['latency']:.2f}s</div>
                  </div>
                  <div class="metric-chip" style="border:1px solid {s['border']}22">
                    <div class="chip-label">Cost</div>
                    <div class="chip-value" style="color:{s['accent']}">${r['cost']:.6f}</div>
                  </div>
                </div>
                """
            header_html += "</div></div>"
            st.markdown(header_html, unsafe_allow_html=True)

    st.markdown(
        '<p class="disclaimer">Prices are illustrative estimates based on published OpenRouter rates and may not reflect current billing.</p>',
        unsafe_allow_html=True,
    )
