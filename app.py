import streamlit as st
import ollama
import streamlit.components.v1 as components
# Page configuration
st.set_page_config(page_title="MailCraft AI", page_icon="✦", layout="centered")

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0c0c0f !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(212, 175, 100, 0.12) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(100, 130, 212, 0.06) 0%, transparent 50%);
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { display: none; }

/* Hide default Streamlit decoration */
#MainMenu, footer, header { visibility: hidden; }

/* ── Main container ── */
.block-container {
    max-width: 680px !important;
    padding: 3.5rem 2rem 4rem !important;
    margin: 0 auto !important;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    margin-bottom: 3rem;
}
.hero-eyebrow {
    font-family: 'DM Sans', sans-serif;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: #c9a84c;
    margin-bottom: 1rem;
}
.hero-title {
    font-family: 'DM Serif Display', serif;
    font-size: clamp(2.2rem, 5vw, 3rem);
    font-weight: 400;
    line-height: 1.18;
    color: #f0ece3;
    margin-bottom: 0.85rem;
    letter-spacing: -0.01em;
}
.hero-title em {
    font-style: italic;
    color: #c9a84c;
}
.hero-sub {
    font-size: 0.95rem;
    color: #7a7870;
    font-weight: 300;
    line-height: 1.6;
    max-width: 440px;
    margin: 0 auto;
}

/* ── Section label ── */
.field-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #5a5852;
    margin-bottom: 0.45rem;
    display: block;
}

/* ── Input fields ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background-color: #14141a !important;
    border: 1.5px solid #242430 !important;
    border-radius: 12px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
    font-weight: 400 !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
    caret-color: #c9a84c !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #c9a84c !important;
    box-shadow: 0 0 0 3px rgba(201, 168, 76, 0.1) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
    color: #3d3d48 !important;
}

/* ── Selectbox ── */
.stSelectbox > div > div {
    background-color: #14141a !important;
    border: 1.5px solid #242430 !important;
    border-radius: 12px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.92rem !important;
}
.stSelectbox > div > div:focus-within {
    border-color: #c9a84c !important;
    box-shadow: 0 0 0 3px rgba(201, 168, 76, 0.1) !important;
}
[data-baseweb="select"] > div {
    background-color: #14141a !important;
    border-color: #242430 !important;
    border-radius: 12px !important;
}

/* ── Tone pills (rendered via HTML) ── */
.tone-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.5rem;
}
.tone-pill {
    background: #14141a;
    border: 1.5px solid #242430;
    border-radius: 100px;
    padding: 0.38rem 1rem;
    font-size: 0.8rem;
    color: #7a7870;
    cursor: pointer;
    transition: all 0.18s ease;
    font-family: 'DM Sans', sans-serif;
}
.tone-pill.active {
    background: rgba(201, 168, 76, 0.12);
    border-color: #c9a84c;
    color: #c9a84c;
    font-weight: 500;
}

/* ── Divider ── */
.custom-divider {
    border: none;
    border-top: 1px solid #1e1e26;
    margin: 2rem 0;
}

/* ── Generate button ── */
.stButton > button {
    background: linear-gradient(135deg, #c9a84c 0%, #e8c96a 50%, #c9a84c 100%) !important;
    background-size: 200% 200% !important;
    color: #0c0c0f !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 12px !important;
    height: 3.2rem !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 24px rgba(201, 168, 76, 0.2) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 32px rgba(201, 168, 76, 0.35) !important;
    background-position: right center !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* Secondary button (copy) */
.stButton:last-child > button {
    background: transparent !important;
    border: 1.5px solid #242430 !important;
    color: #7a7870 !important;
    box-shadow: none !important;
    font-size: 0.8rem !important;
    height: 2.6rem !important;
    letter-spacing: 0.05em !important;
}
.stButton:last-child > button:hover {
    border-color: #5a5852 !important;
    color: #e8e4dc !important;
    transform: none !important;
    box-shadow: none !important;
}

/* ── Result area ── */
.result-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 1rem;
}
.result-dot {
    width: 7px; height: 7px;
    background: #c9a84c;
    border-radius: 50%;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(0.8); }
}
.result-label {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #5a5852;
}

/* Output textarea */
.stTextArea:last-of-type > div > div > textarea {
    background-color: #0f0f14 !important;
    border: 1.5px solid #1e1e2a !important;
    border-radius: 14px !important;
    color: #d8d4cc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.88rem !important;
    line-height: 1.75 !important;
    padding: 1.2rem 1.2rem !important;
}

/* ── Streamlit label override ── */
label[data-testid="stWidgetLabel"],
.stTextInput label, .stTextArea label, .stSelectbox label {
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: #5a5852 !important;
    font-family: 'DM Sans', sans-serif !important;
    margin-bottom: 0.3rem !important;
}

/* ── Subheader ── */
h3 {
    font-family: 'DM Serif Display', serif !important;
    font-size: 1.1rem !important;
    color: #e8e4dc !important;
    font-weight: 400 !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] { color: #c9a84c !important; }
.stSpinner > div { border-top-color: #c9a84c !important; }

/* ── Warning / Error ── */
.stAlert {
    background-color: #1a1510 !important;
    border: 1px solid #3d2e10 !important;
    border-radius: 10px !important;
    color: #c9a84c !important;
}
[data-testid="stNotification"] {
    border-radius: 10px !important;
}

/* ── Horizontal rule ── */
hr {
    border: none !important;
    border-top: 1px solid #1e1e26 !important;
    margin: 2rem 0 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #2a2a35; border-radius: 2px; }
::-webkit-scrollbar-thumb:hover { background: #3d3d4d; }
</style>
""", unsafe_allow_html=True)

# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">✦ AI-Powered Email Composer</div>
    <div class="hero-title">Write the <em>perfect</em> email,<br>tailored to anyone.</div>
    <div class="hero-sub">Describe your purpose and recipient — we'll craft the tone, structure, and wording for you.</div>
</div>
""", unsafe_allow_html=True)

# ── Form ──────────────────────────────────────────────────────────────────────
recipient = st.text_input("Recipient", placeholder="e.g. HR manager...")
purpose = st.text_area("Purpose", height=130)

tone_options = ["Auto (infer from recipient)", "Formal", "Professional", "Friendly", "Casual", "Persuasive", "Apologetic"]
tone = st.selectbox("Tone", options=tone_options, index=2)

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

# ── Generate ──────────────────────────────────────────────────────────────────
if st.button("✦  Generate Email", type="primary", use_container_width=True):
    if not recipient or not purpose:
        st.warning("Please fill in both the recipient and the purpose.")
    else:
        with st.spinner("Crafting your email..."):
            prompt = f"""
            Write an email with the following details:
            Recipient: {recipient}
            Purpose: {purpose}
            Tone: {tone}

            Format:
            - Start with 'SUBJECT:' followed by a professional subject line.
            - Followed by the email body.
            - Use [Placeholders] for specific details like names or dates.
            """
            try:
                response = ollama.generate(model='llama3.2', prompt=prompt)
                email_text = response['response']

                st.divider()

                st.markdown("""
                <div class="result-header">
                    <div class="result-dot"></div>
                    <div class="result-label">Generated Email</div>
                </div>
                """, unsafe_allow_html=True)

                # ✅ EMAIL OUTPUT
                st.text_area("", value=email_text, height=400, label_visibility="collapsed")

                # ✅ FIXED COPY BUTTON (CORRECT INDENTATION)
                copy_html = f"""
                <textarea id="emailText" style="opacity:0; position:absolute;">{email_text}</textarea>

                <button onclick="
                    var copyText = document.getElementById('emailText');
                    copyText.select();
                    document.execCommand('copy');
                    this.innerText = 'Copied!';
                    setTimeout(() => this.innerText = '⎘ Copy to Clipboard', 1500);
                "
                style="
                    width:100%;
                    height:2.6rem;
                    border-radius:12px;
                    border:1.5px solid #242430;
                    background:transparent;
                    color:#7a7870;
                    cursor:pointer;
                    margin-top:8px;
                ">
                ⎘ Copy to Clipboard
                </button>
                """

                components.html(copy_html, height=70)

            except Exception as e:
                st.error(f"Make sure Ollama is running locally. Error: {e}")

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; margin-top: 4rem; font-size: 0.68rem;
     letter-spacing: 0.1em; text-transform: uppercase; color: #2e2e38;">
    MailCraft AI · Powered by Ollama
</div>
""", unsafe_allow_html=True)