import streamlit as st
import requests
import os
from dotenv import load_dotenv
from PIL import Image
import io

# Load API key
load_dotenv()
HF_TOKEN = os.getenv("HF_API_TOKEN")

# Page config
st.set_page_config(
    page_title="Hey Buddy, Generate Your Image",
    page_icon="🎨",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Pacifico&family=Nunito:wght@400;600;700;800&display=swap');

    .stApp {
        background: linear-gradient(-45deg, #0f0c29, #1a1a2e, #16213e, #0f3460);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
        color: #e0e0e0;
        min-height: 100vh;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .main-title {
        font-family: 'Pacifico', cursive;
        font-size: 2.8rem;
        text-align: center;
        background: linear-gradient(90deg, #f093fb, #f5576c, #fda085, #f6d365);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.2rem;
        padding-top: 2rem;
        animation: titlePulse 3s ease-in-out infinite;
    }

    @keyframes titlePulse {
        0%, 100% { filter: drop-shadow(0 0 20px rgba(240, 147, 251, 0.4)); }
        50% { filter: drop-shadow(0 0 35px rgba(245, 87, 108, 0.6)); }
    }

    .subtitle {
        font-family: 'Nunito', sans-serif;
        font-size: 1.05rem;
        text-align: center;
        color: rgba(255,255,255,0.5);
        margin-bottom: 2.5rem;
        letter-spacing: 1px;
    }

    .prompt-card {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(240, 147, 251, 0.2);
        border-radius: 20px;
        padding: 2rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        margin-bottom: 1.5rem;
    }

    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.08) !important;
        border: 2px solid rgba(240, 147, 251, 0.3) !important;
        border-radius: 14px !important;
        color: #ffffff !important;
        font-family: 'Nunito', sans-serif !important;
        font-size: 1rem !important;
        padding: 0.9rem 1.2rem !important;
        transition: all 0.3s ease !important;
    }

    .stTextInput > div > div > input:focus {
        border: 2px solid #f093fb !important;
        box-shadow: 0 0 20px rgba(240, 147, 251, 0.25) !important;
        background: rgba(255,255,255,0.12) !important;
    }

    .stTextInput > div > div > input::placeholder {
        color: rgba(255,255,255,0.3) !important;
    }

    .stTextInput label {
        font-family: 'Nunito', sans-serif !important;
        color: #f093fb !important;
        font-size: 0.95rem !important;
        font-weight: 700 !important;
        letter-spacing: 1px !important;
    }

    .stButton > button {
        width: 100% !important;
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 50%, #fda085 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 14px !important;
        padding: 0.9rem 2rem !important;
        font-family: 'Nunito', sans-serif !important;
        font-size: 1.1rem !important;
        font-weight: 800 !important;
        letter-spacing: 1px !important;
        box-shadow: 0 4px 20px rgba(240, 147, 251, 0.4) !important;
        margin-top: 0.8rem !important;
        transition: all 0.3s ease !important;
    }

    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 30px rgba(240, 147, 251, 0.6) !important;
    }

    .image-card {
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(240, 147, 251, 0.15);
        border-radius: 20px;
        padding: 1.5rem;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        margin-top: 1.5rem;
    }

    .stDownloadButton > button {
        width: 100% !important;
        background: rgba(240, 147, 251, 0.1) !important;
        border: 2px solid rgba(240, 147, 251, 0.4) !important;
        color: #f093fb !important;
        border-radius: 14px !important;
        font-family: 'Nunito', sans-serif !important;
        font-size: 1rem !important;
        font-weight: 700 !important;
        padding: 0.7rem !important;
        transition: all 0.3s ease !important;
        margin-top: 1rem !important;
    }

    .stDownloadButton > button:hover {
        background: rgba(240, 147, 251, 0.2) !important;
        box-shadow: 0 4px 20px rgba(240, 147, 251, 0.3) !important;
        transform: translateY(-2px) !important;
    }

    .stSuccess {
        background: rgba(0, 220, 130, 0.1) !important;
        border: 1px solid rgba(0, 220, 130, 0.3) !important;
        border-radius: 12px !important;
    }

    .stInfo {
        background: rgba(240, 147, 251, 0.08) !important;
        border: 1px solid rgba(240, 147, 251, 0.25) !important;
        border-radius: 12px !important;
    }

    .stWarning {
        background: rgba(255, 200, 0, 0.08) !important;
        border: 1px solid rgba(255, 200, 0, 0.3) !important;
        border-radius: 12px !important;
    }

    .fancy-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(240, 147, 251, 0.5), rgba(245, 87, 108, 0.5), transparent);
        margin: 2rem 0;
    }

    .history-title {
        font-family: 'Pacifico', cursive;
        font-size: 1.4rem;
        text-align: center;
        background: linear-gradient(90deg, #f093fb, #f5576c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
    }

    .prompt-tag {
        background: rgba(240, 147, 251, 0.1);
        border: 1px solid rgba(240, 147, 251, 0.2);
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-family: 'Nunito', sans-serif;
        font-size: 0.9rem;
        color: rgba(255,255,255,0.7);
        font-style: italic;
        text-align: center;
        margin-bottom: 1rem;
    }

    .stImage img {
        border-radius: 14px !important;
        box-shadow: 0 4px 30px rgba(0,0,0,0.5) !important;
    }

    .stSpinner > div {
        border-top-color: #f093fb !important;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-title">Hey Buddy, Generate Your Image! 🎨</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">✨ Describe anything — watch it come to life in seconds ✨</div>', unsafe_allow_html=True)

# Initialize session state
if "generated_images" not in st.session_state:
    st.session_state.generated_images = []

# Input card
st.markdown('<div class="prompt-card">', unsafe_allow_html=True)
prompt = st.text_input(
    "🖊️ DESCRIBE YOUR IMAGE",
    placeholder="A magical forest with glowing mushrooms and fireflies at midnight..."
)
generate_clicked = st.button("🚀 Generate My Image!")
st.markdown('</div>', unsafe_allow_html=True)

# Generate
if generate_clicked:
    if not prompt:
        st.warning("⚠️ Hey buddy! Type something first so I can create magic for you!")
    else:
        with st.spinner("🎨 Creating your masterpiece... hold tight buddy!"):
            try:
                API_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
                headers = {"Authorization": f"Bearer {HF_TOKEN}"}
                payload = {"inputs": prompt}
                response = requests.post(API_URL, headers=headers, json=payload)

                if response.status_code == 200:
                    image = Image.open(io.BytesIO(response.content))
                    buf = io.BytesIO()
                    image.save(buf, format="PNG")
                    st.session_state.generated_images.insert(0, {
                        "image": buf.getvalue(),
                        "prompt": prompt
                    })
                    st.success("🎉 Woohoo! Your image is ready buddy!")
                else:
                    st.error(f"Oops! Something went wrong: {response.status_code}")

            except Exception as e:
                st.error(f"Error: {str(e)}")

# Show latest image
if st.session_state.generated_images:
    latest = st.session_state.generated_images[0]

    st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="image-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="prompt-tag">🎭 "{latest["prompt"]}"</div>', unsafe_allow_html=True)
    st.image(latest["image"], width=700)
    st.markdown('</div>', unsafe_allow_html=True)

    st.download_button(
        label="⬇️ Download Your Masterpiece",
        data=latest["image"],
        file_name="my_ai_image.png",
        mime="image/png"
    )

    st.info("💡 Want another one? Just update your prompt above and hit Generate again!")

    # History
    if len(st.session_state.generated_images) > 1:
        st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="history-title">🖼️ Your Previous Creations</div>', unsafe_allow_html=True)
        cols = st.columns(2)
        for i, item in enumerate(st.session_state.generated_images[1:5]):
            with cols[i % 2]:
                st.image(item["image"], width=300)
                st.caption(f'"{item["prompt"][:40]}..."' if len(item["prompt"]) > 40 else f'"{item["prompt"]}"')