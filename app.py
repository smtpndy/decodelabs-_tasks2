# =============================================================
#  AI Copywriting & Tone Transformer
#  Built with: Python · Streamlit · Google Gemini API
# =============================================================

import os
import streamlit as st
from dotenv import load_dotenv
import google.generativeai as genai

# ─────────────────────────────────────────
# 1. Load environment variables from .env
# ─────────────────────────────────────────
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ─────────────────────────────────────────
# 2. Configure Gemini API
# ─────────────────────────────────────────
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)


# ─────────────────────────────────────────
# 3. Helper: Build the dynamic prompt
# ─────────────────────────────────────────
def build_prompt(product_name: str, product_description: str, platform: str, tone: str) -> str:
    """
    Construct a detailed prompt for the Gemini model based on user inputs.
    """
    platform_guidelines = {
        "Instagram": (
            "Write an engaging Instagram caption. "
            "Use relevant emojis, line breaks for readability, and include 10–15 trending hashtags at the end."
        ),
        "LinkedIn": (
            "Write a professional LinkedIn post. "
            "Start with a compelling hook, use short paragraphs, and end with a clear call-to-action. "
            "Avoid excessive hashtags — use 3–5 relevant ones maximum."
        ),
        "Email": (
            "Write a compelling marketing email. "
            "Include a catchy subject line (labeled 'Subject:'), a warm greeting, "
            "a persuasive body with the product benefits, and a strong call-to-action (CTA) at the end."
        ),
    }

    tone_guidelines = {
        "Professional": "Use a polished, authoritative, and formal tone. Focus on value and credibility.",
        "Friendly":     "Use a warm, conversational, and approachable tone. Make the reader feel welcome.",
        "Funny":        "Use humor, wit, and playful language. Keep it light-hearted and entertaining.",
        "Persuasive":   "Use compelling arguments, urgency, and benefit-driven language to drive action.",
    }

    prompt = f"""
You are an expert marketing copywriter specializing in {platform} content.

Your task is to write high-converting marketing copy for the following product:

Product Name: {product_name}
Product Description: {product_description}

Platform Instructions: {platform_guidelines[platform]}
Tone Instructions: {tone_guidelines[tone]}

Guidelines:
- Be creative and original.
- Make the copy engaging and tailored specifically for {platform}.
- Reflect the "{tone}" tone throughout.
- Do NOT add any preamble like "Here is your copy:" — just output the copy directly.
"""
    return prompt.strip()


# ─────────────────────────────────────────
# 4. Helper: Call the Gemini API
# ─────────────────────────────────────────
def generate_copy(prompt: str, temperature: float) -> str:
    """
    Send the prompt to Google Gemini and return the generated text.
    Raises an exception on API errors (handled in the UI layer).
    """
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=genai.GenerationConfig(
            temperature=temperature,
            max_output_tokens=1024,
        ),
    )
    response = model.generate_content(prompt)
    return response.text


# ─────────────────────────────────────────
# 5. Validate user inputs
# ─────────────────────────────────────────
def validate_inputs(product_name: str, product_description: str) -> list[str]:
    """
    Return a list of validation error messages.
    Empty list means all inputs are valid.
    """
    errors = []
    if not product_name.strip():
        errors.append("⚠️ **Product Name** cannot be empty.")
    if not product_description.strip():
        errors.append("⚠️ **Product Description** cannot be empty.")
    return errors


# ─────────────────────────────────────────
# 6. Streamlit Page Config
# ─────────────────────────────────────────
st.set_page_config(
    page_title="AI Copywriting & Tone Transformer",
    page_icon="✍️",
    layout="centered",
    initial_sidebar_state="collapsed",
)


# ─────────────────────────────────────────
# 7. Custom CSS — clean, modern styling
# ─────────────────────────────────────────
st.markdown("""
<style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Page background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* Main container card */
    .main-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        backdrop-filter: blur(12px);
        margin-bottom: 1.5rem;
    }

    /* Hero header */
    .hero-header {
        text-align: center;
        padding: 1.5rem 0 2rem 0;
    }

    .hero-title {
        font-size: 2.4rem;
        font-weight: 700;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.4rem;
        line-height: 1.2;
    }

    .hero-subtitle {
        color: rgba(255,255,255,0.55);
        font-size: 1rem;
        font-weight: 400;
    }

    /* Section labels */
    .section-label {
        color: rgba(255,255,255,0.85);
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }

    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div {
        background: rgba(255,255,255,0.07) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 10px !important;
        color: white !important;
        font-family: 'Inter', sans-serif !important;
    }

    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 0 2px rgba(167, 139, 250, 0.25) !important;
    }

    /* Slider */
    .stSlider > div > div > div > div {
        background: linear-gradient(90deg, #a78bfa, #60a5fa) !important;
    }

    /* Generate button */
    .stButton > button {
        background: linear-gradient(135deg, #a78bfa, #7c3aed) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.03em !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        cursor: pointer !important;
        font-family: 'Inter', sans-serif !important;
    }

    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(167, 139, 250, 0.45) !important;
        background: linear-gradient(135deg, #b99eff, #8b5cf6) !important;
    }

    .stButton > button:active {
        transform: translateY(0px) !important;
    }

    /* Output text area */
    .output-box {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(167, 139, 250, 0.35);
        border-radius: 14px;
        padding: 1.2rem 1.4rem;
        color: rgba(255,255,255,0.9);
        font-size: 0.95rem;
        line-height: 1.7;
        white-space: pre-wrap;
        word-wrap: break-word;
        min-height: 150px;
        margin-top: 0.5rem;
    }

    /* Download button */
    .stDownloadButton > button {
        background: rgba(255,255,255,0.07) !important;
        color: rgba(255,255,255,0.85) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
        border-radius: 10px !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
        transition: all 0.25s ease !important;
        font-family: 'Inter', sans-serif !important;
    }

    .stDownloadButton > button:hover {
        background: rgba(255,255,255,0.12) !important;
        border-color: rgba(167, 139, 250, 0.5) !important;
    }

    /* Alert / info boxes */
    .stAlert {
        border-radius: 10px !important;
        border: none !important;
    }

    /* Divider */
    hr {
        border-color: rgba(255,255,255,0.08) !important;
        margin: 1.5rem 0 !important;
    }

    /* Badge chips for platform/tone */
    .badge {
        display: inline-block;
        background: rgba(167, 139, 250, 0.18);
        color: #c4b5fd;
        border: 1px solid rgba(167, 139, 250, 0.35);
        border-radius: 20px;
        padding: 0.2rem 0.75rem;
        font-size: 0.78rem;
        font-weight: 500;
        margin-right: 0.4rem;
    }

    /* API key warning */
    .api-warning {
        background: rgba(239, 68, 68, 0.12);
        border: 1px solid rgba(239, 68, 68, 0.35);
        border-radius: 12px;
        padding: 1rem 1.2rem;
        color: #fca5a5;
        font-size: 0.9rem;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: rgba(255,255,255,0.3);
        font-size: 0.78rem;
        padding: 1.5rem 0 0.5rem 0;
    }

    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
# 8. Hero Header
# ─────────────────────────────────────────
st.markdown("""
<div class="hero-header">
    <div class="hero-title">✍️ AI Copywriting &amp; Tone Transformer</div>
    <div class="hero-subtitle">Generate platform-specific marketing copy powered by Google Gemini</div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────
# 9. API Key check banner
# ─────────────────────────────────────────
if not GOOGLE_API_KEY:
    st.markdown("""
    <div class="api-warning">
        🔑 <strong>API Key Missing:</strong> Please add your <code>GOOGLE_API_KEY</code>
        to the <code>.env</code> file and restart the app.
        See <code>.env.example</code> for reference.
    </div>
    """, unsafe_allow_html=True)
    st.stop()  # Stop rendering the rest of the app until key is set


# ─────────────────────────────────────────
# 10. Input Form
# ─────────────────────────────────────────
with st.container():
    st.markdown('<div class="main-card">', unsafe_allow_html=True)

    # ── Product Name ──
    st.markdown('<p class="section-label">📦 Product Name</p>', unsafe_allow_html=True)
    product_name = st.text_input(
        label="Product Name",
        placeholder="e.g. GlowBoost Vitamin C Serum",
        label_visibility="collapsed",
        key="product_name",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Product Description ──
    st.markdown('<p class="section-label">📝 Product Description</p>', unsafe_allow_html=True)
    product_description = st.text_area(
        label="Product Description",
        placeholder=(
            "e.g. A lightweight daily serum with 20% Vitamin C that brightens skin, "
            "reduces dark spots, and boosts collagen production for a radiant glow."
        ),
        height=130,
        label_visibility="collapsed",
        key="product_description",
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Platform & Tone — side by side ──
    col_platform, col_tone = st.columns(2)

    with col_platform:
        st.markdown('<p class="section-label">🌐 Platform</p>', unsafe_allow_html=True)
        platform = st.selectbox(
            label="Platform",
            options=["Instagram", "LinkedIn", "Email"],
            label_visibility="collapsed",
            key="platform",
        )

    with col_tone:
        st.markdown('<p class="section-label">🎭 Tone</p>', unsafe_allow_html=True)
        tone = st.selectbox(
            label="Tone",
            options=["Professional", "Friendly", "Funny", "Persuasive"],
            label_visibility="collapsed",
            key="tone",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Temperature Slider ──
    st.markdown(
        '<p class="section-label">🌡️ Creativity / Temperature '
        '<span style="color:rgba(255,255,255,0.4);font-weight:400;text-transform:none;letter-spacing:0;">'
        '— lower = focused, higher = creative</span></p>',
        unsafe_allow_html=True,
    )
    temperature = st.slider(
        label="Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.05,
        label_visibility="collapsed",
        key="temperature",
    )
    # Show live temperature badge
    st.markdown(
        f'<span class="badge">Temp: {temperature:.2f}</span>'
        f'<span class="badge">{platform}</span>'
        f'<span class="badge">{tone}</span>',
        unsafe_allow_html=True,
    )

    st.markdown("<br><br>", unsafe_allow_html=True)

    # ── Generate Button ──
    generate_clicked = st.button("✨ Generate Copy", key="generate_btn")

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────
# 11. Generation Logic
# ─────────────────────────────────────────
if generate_clicked:

    # --- Validate inputs ---
    errors = validate_inputs(product_name, product_description)

    if errors:
        # Show all validation errors
        for err in errors:
            st.error(err)

    else:
        # --- Show a spinner while generating ---
        with st.spinner("🤖 Gemini is crafting your copy..."):
            try:
                # Build prompt and call API
                prompt = build_prompt(product_name, product_description, platform, tone)
                generated_copy = generate_copy(prompt, temperature)

                # Persist generated copy in session state so it survives reruns
                st.session_state["generated_copy"] = generated_copy
                st.session_state["copy_meta"] = {
                    "product": product_name,
                    "platform": platform,
                    "tone": tone,
                }

            except Exception as e:
                # Graceful error handling
                st.error(f"❌ **API Error:** {str(e)}")
                st.info(
                    "💡 **Tip:** Check that your `GOOGLE_API_KEY` is valid and that "
                    "you have access to the `gemini-1.5-flash` model."
                )


# ─────────────────────────────────────────
# 12. Display Output (persisted in session)
# ─────────────────────────────────────────
if "generated_copy" in st.session_state and st.session_state["generated_copy"]:

    st.markdown("---")

    # Output header with metadata badges
    meta = st.session_state.get("copy_meta", {})
    st.markdown(
        f'<p class="section-label">📋 Generated Copy</p>'
        f'<span class="badge">📦 {meta.get("product","")}</span>'
        f'<span class="badge">🌐 {meta.get("platform","")}</span>'
        f'<span class="badge">🎭 {meta.get("tone","")}</span>',
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # Display copy inside styled box
    copy_text = st.session_state["generated_copy"]
    st.markdown(
        f'<div class="output-box">{copy_text}</div>',
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Action buttons: Copy hint + Download ──
    col_info, col_download = st.columns([2, 1])

    with col_info:
        # Streamlit doesn't have a native copy-to-clipboard button,
        # so we use a text_area trick that lets users select all & copy
        st.text_area(
            label="📋 Select all & copy (Ctrl+A → Ctrl+C)",
            value=copy_text,
            height=80,
            key="copy_area",
        )

    with col_download:
        st.markdown("<br>", unsafe_allow_html=True)
        # Prepare a clean filename
        safe_name = product_name.strip().replace(" ", "_")[:30]
        filename = f"{safe_name}_{platform}_{tone}.txt"

        st.download_button(
            label="⬇️ Download as TXT",
            data=copy_text,
            file_name=filename,
            mime="text/plain",
            key="download_btn",
        )


# ─────────────────────────────────────────
# 13. Footer
# ─────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with ❤️ using Streamlit &amp; Google Gemini · AI Copywriting &amp; Tone Transformer
</div>
""", unsafe_allow_html=True)
