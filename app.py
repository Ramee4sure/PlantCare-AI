
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from gemini_explanation import analyze_leaf_image

# Load Gemini API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

client = genai.Client(api_key=api_key) if api_key else None

# Page configuration

# Custom styling
# Custom styling
st.markdown("""

""", unsafe_allow_html=True)


# Introduction

# Application header
st.title("🌱 PlantCare AI")
st.subheader("Healthy crops. Better decisions.")

st.write(
    """
    Your AI-powered plant health assessment assistant.

    Upload a clear image of a cassava, tomato, or maize leaf
    to examine visible symptoms and receive practical
    agricultural guidance.
    """
)

st.markdown("**Supported crops**")
st.markdown("🌿 Cassava　 🍅 Tomato　 🌽 Maize")

st.info(
    "PlantCare AI provides experimental AI assessments. "
    "Results are not confirmed plant disease diagnoses."
)


# Language selection
language = st.selectbox(
    "Preferred explanation language",
    ["English", "Hausa", "Yoruba"]
)

# Image upload

# Image upload section
st.divider()

st.subheader("📷 Upload a Plant Image")

st.write(
    "Choose a clear photograph of an individual leaf "
    "for a more useful visual assessment."
)

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"],
    help="Supported formats: JPG, JPEG and PNG."
)


if uploaded_file:
    st.image(
        uploaded_file,
        caption="Uploaded leaf image",
        use_container_width=True
    )

    if st.button("🔍 Analyse Image"):
        if client is None:
            st.error("Gemini API key not found.")
        else:
            with st.spinner("Examining your image..."):
                try:
                    image_bytes = uploaded_file.getvalue()

                    result = analyze_leaf_image(
                        client,
                        image_bytes,
                        uploaded_file.type,
                        language
                    )

                    st.divider()
                    st.subheader("🌿 Your PlantCare AI Assessment")
                    st.markdown(result)

                    st.caption(
                        "This assessment is AI-generated and should be "
                        "verified by an agricultural extension officer "
                        "before making major crop-management decisions."
                    )

                except Exception as e:
                    st.error(
                       "We couldn't analyse your image at the moment. "
                       "Please check your internet connection and try again."
                   )
                    print(f"PlantCare AI error: {type(e).__name__}")
