import streamlit as st
from PIL import Image
from backend.model import ImageCaptioner
import torch

# Configure the page
st.set_page_config(
    page_title="VisionVoice - AI Image Caption Generator",
    page_icon="✨",
    layout="centered"
)

# Custom CSS to try and maintain some of the premium aesthetic
st.markdown("""
    <style>
    .stApp > header {
        background-color: transparent;
    }
    .stApp {
        background: linear-gradient(135deg, #1a1c29 0%, #0f1016 100%);
        color: #ffffff;
    }
    /* Style the main title */
    h1 {
        text-align: center;
        background: linear-gradient(to right, #ffffff, #9b8bfc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        margin-bottom: 0rem !important;
    }
    .subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    /* Style the button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #8b5cf6 0%, #6d28d9 100%);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(139, 92, 246, 0.3);
    }
    /* Generated text container */
    .caption-box {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
        border-left: 4px solid #8b5cf6;
    }
    .caption-title {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #94a3b8;
        margin-bottom: 0.5rem;
    }
    .caption-text {
        font-size: 1.1rem;
        line-height: 1.6;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize and cache the model loader so it doesn't reload on every interaction
@st.cache_resource
def get_captioner():
    return ImageCaptioner()

st.title("VisionVoice")
st.markdown('<div class="subtitle">Transform your images into descriptive stories with AI.</div>', unsafe_allow_html=True)

# Use Streamlit's built-in file uploader
uploaded_file = st.file_uploader("Drop an image here", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption='Uploaded Image', use_container_width=True)
    
    # Generate button
    if st.button("Generate Caption"):
        # Show a spinner while loading/generating
        with st.spinner("Analyzing image and generating caption... (this might take a moment if it's the first run)"):
            try:
                # Load model
                captioner = get_captioner()
                
                # Generate caption
                caption = captioner.generate_caption(image)
                
                # Display result in custom styled box
                st.markdown(f"""
                    <div class="caption-box">
                        <div class="caption-title">Generated Caption</div>
                        <div class="caption-text">{caption}</div>
                    </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
