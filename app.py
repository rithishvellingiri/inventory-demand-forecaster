import streamlit as st
import pandas as pd
import os
from utils.data_gen import generate_sample_data

# Page Configuration
st.set_page_config(
    page_title="Inventory Demand Forecaster",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium CSS for high-end look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main background */
    .stApp {
        background: radial-gradient(circle at top right, #1a2a6c, #b21f1f, #fdbb2d);
        background-attachment: fixed;
    }

    /* Glassmorphism containers */
    div[data-testid="stVerticalBlock"] > div:has(div.premium-card) {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 25px;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(13, 17, 23, 0.8) !important;
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Metrics Styling */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.07);
        border-radius: 15px;
        padding: 20px !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #e0e0e0 !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    h1, h2, h3 {
        color: #ffffff !important;
        font-weight: 700 !important;
        letter-spacing: -0.5px;
    }

    /* Primary Button */
    .stButton > button {
        background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(79, 172, 254, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(79, 172, 254, 0.6);
    }
</style>
""", unsafe_allow_html=True)

# Authentication System
def check_password():
    """Returns True if the user had the correct password."""
    def password_entered():
        if st.session_state["username"] == "admin" and st.session_state["password"] == "admin123":
            st.session_state["password_correct"] = True
            del st.session_state["password"] 
            del st.session_state["username"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.markdown("<h1 style='text-align: center;'>💎 Inventory Demand Forecaster</h1>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<div class='premium-card'>", unsafe_allow_html=True)
            st.title("🔐 Login")
            st.text_input("Username", key="username")
            st.text_input("Password", type="password", key="password")
            st.button("Enter Dashboard", on_click=password_entered)
            st.markdown("</div>", unsafe_allow_html=True)
        return False
    elif not st.session_state["password_correct"]:
        st.title("🔐 Login")
        st.text_input("Username", key="username")
        st.text_input("Password", type="password", key="password")
        st.button("Enter Dashboard", on_click=password_entered)
        st.error("😕 Authentication Failed. Please check your credentials.")
        return False
    else:
        return True

def main():
    if not check_password():
        st.stop()
        
    # Sidebar
    st.sidebar.markdown("<h2 style='text-align: center;'>📦 INVENTORY AI</h2>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
    
    # Initialize data if not exists
    if not os.path.exists('data/sample_sales_data.csv'):
        with st.spinner("Initializing Enterprise Data..."):
            generate_sample_data()
            
    st.title("🚀 Strategic Demand Intelligence")
    st.markdown("---")
    
    # Hero Section
    col1, col2 = st.columns([1.5, 1])
    with col1:
        st.markdown(f"""
        ### Welcome back, **Admin**
        Elevate your supply chain management with our state-of-the-art forecasting engine. 
        Leverage machine learning to anticipate market shifts and optimize inventory levels with surgical precision.
        """)
        
        st.info("💡 **Ready to explore?** Check the sidebar for navigation. Start with the **Dashboard** for a high-level overview.")
    
    with col2:
        st.image("https://img.freepik.com/free-vector/modern-dashboard-interface-with-infographics_23-2148386377.jpg", use_column_width=True)

    # Footer
    st.markdown("---")
    st.caption("✨ Enterprise Edition v2.0 | Powered by Advanced AI")

if __name__ == "__main__":
    main()
