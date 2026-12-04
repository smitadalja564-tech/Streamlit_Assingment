# =====================================================
# SESSION 1 - STREAMLIT ASSIGNMENT
# Digital Chai Stall Card
# =====================================================

import streamlit as st
import datetime

# Page Config
st.set_page_config(
    page_title="Chai Stall Card",
    page_icon="☕",
    layout="centered"
)

# Title
st.title("☕ Rajwadi Chai Corner")

# Subtitle
st.subheader("Menu")

# Menu Items
st.markdown("""
- **Masala Chai** - ₹20
- **Elaichi Chai** - ₹25
- Ginger Chai - ₹30
- Lemon Tea - ₹25
- Green Tea - ₹35
- Cold Coffee - ₹60
- Chocolate Tea - ₹40
""")

# Shop Information
st.write("📍 Location: Surat, Gujarat")

st.write("🕒 Opening Hours: 7:00 AM to 10:00 PM")

# Auto Refresh Time
current_time = datetime.datetime.now().strftime("%H:%M:%S")

st.write(f"⏰ Last Updated: {current_time}")

# Footer
st.caption("Made with ❤️ using Streamlit")

# Optional Success Message
st.success("Welcome to Rajwadi Chai Corner!")