import streamlit as st
from pathlib import Path
import base64

# ========== CONFIG ==========
st.set_page_config(page_title="Just a freaking Test", layout="wide")

# ========== BACKGROUND IMAGE ==========
def set_background(image_path: str):
    """Set background image from local file."""
    with open(image_path, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()
    css = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    [data-testid="stHeader"] {{
        background: rgba(0, 0, 0, 0.5);
    }}
    footer {{
        visibility: hidden;
    }}
    .footer {{
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        text-align: center;
        color: white;
        padding: 10px;
        background: rgba(0,0,0,0.6);
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# Set the background
set_background("Utils/Images/background.jpg")

# ========== MAIN TITLE ==========
st.markdown("<h1 style='text-align:center; color:white;'>Just a freaking Test</h1>", unsafe_allow_html=True)
st.markdown("---")

# ========== HEADER TABS ==========
tabs = st.tabs(["🏠 Home", "📊 Dashboard", "⚙️ Settings", "📞 Contact"])

with tabs[0]:
    st.subheader("Welcome to the Home Tab")
    st.write("This is a placeholder for your main content.")

with tabs[1]:
    st.subheader("Dashboard")
    st.write("You can add graphs, charts, or metrics here.")

with tabs[2]:
    st.subheader("Settings")
    st.write("Adjust your preferences here.")

with tabs[3]:
    st.subheader("Contact")
    st.write("This is where you can display contact info or forms.")

# ========== FOOTER ==========
st.markdown("""
    <div class='footer'>
        <p>© 2025 Just a Freaking Test — Made with ❤️ using Streamlit</p>
    </div>
""", unsafe_allow_html=True)
