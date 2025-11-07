import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_handler import load_data, show_summary
from utils.ai_query import analyze_with_ai
from utils.visualizer import generate_chart
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(
    page_title="InsightGenie - AI Business Dashboard",
    layout="wide",
    page_icon="📊"
)

# 🖌️ Custom CSS for stylish UI
st.markdown("""
    <style>
    body {
        background-color: #0E1117;
        color: #E0E0E0;
        font-family: 'Poppins', sans-serif;
    }
    .stButton>button {
        background-color: #1F51FF;
        color: white;
        border-radius: 10px;
        height: 2.5em;
        width: 12em;
        font-size: 16px;
    }
    .stTextInput>div>div>input {
        background-color: #1c1e26;
        color: #E0E0E0;
        border-radius: 8px;
    }
    h1, h2, h3 {
        color: #1F51FF;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📊 InsightGenie: AI Business Insights Dashboard")
st.markdown("### Upload your data and talk to your business in plain English!")

# File uploader
uploaded_file = st.file_uploader("📁 Upload CSV file", type=["csv"])

if uploaded_file:
    df = load_data(uploaded_file)
    st.success("✅ Data loaded successfully!")
    st.write(show_summary(df))

    with st.expander("🔍 Data Preview"):
        st.dataframe(df.head())

    st.subheader("📈 Visual Analytics")
    chart_type = st.selectbox("Choose Chart Type", ["Bar", "Line", "Scatter", "Pie"])
    generate_chart(df, chart_type)

    # 🧠 Chat Interface
    st.subheader("💬 Chat with InsightGenie")

    # Keep message history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input area (ChatGPT-like)
    if prompt := st.chat_input("Ask your business question..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("🤖 Thinking..."):
                response = analyze_with_ai(df, prompt)
                st.markdown(response)

        # Store assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})

else:
    st.info("👆 Upload a CSV file to get started.")
