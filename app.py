import os
import streamlit as st
import pandas as pd
from core.test_generator import generate_test_cases
from core.formatter import format_test_cases_as_table
from exporters.robot_exporter import export_to_robot
from dotenv import load_dotenv

load_dotenv()

# Page Config
st.set_page_config(
    page_title="AI Test Case Generator",
    page_icon="🧪",
    layout="wide"
)

# Title & Header
st.title("🧪 AI-Assisted Test Case Generator")
st.markdown("""
Generate high-quality, tester-centric test cases.
**Powered by Groq (Llama 3)** - Super fast & free.
""")

# Sidebar
with st.sidebar:
    st.header("Settings")
    
    # Check for API Key
    api_key_exists = bool(os.getenv("GROQ_API_KEY"))
    
    if not api_key_exists:
        st.error("⚠️ GROQ_API_KEY is missing from .env")
        st.info("Get a free key at: console.groq.com")
    
    # Mock Mode Toggle
    use_mock = st.checkbox("Use Mock Mode", value=not api_key_exists)
    
    if use_mock:
        st.info("ℹ️ Running in Mock Mode.")
    else:
        st.success("✅ Connected to Groq AI" if api_key_exists else "Waiting for Key...")

    st.divider()
    st.caption("Model: Llama-3.3-70b-versatile")

# Main Input Area
st.subheader("1. Enter User Story")
user_story = st.text_area(
    "Describe features & acceptance criteria:",
    height=150,
    placeholder="As a user, I want to..."
)

# Button
generate_btn = st.button("Generate Test Cases", type="primary")

# Logic
if generate_btn:
    if not user_story.strip():
        st.warning("Please enter a user story first.")
    else:
        with st.spinner("Generating test cases..."):
            try:
                # 1. Generate
                raw_cases = generate_test_cases(user_story, mock_mode=use_mock)
                
                # 2. Format
                formatted_cases = format_test_cases_as_table(raw_cases)
                
                # 3. Display
                st.subheader(f"2. Generated {len(formatted_cases)} Test Cases")
                
                # Dataframe display
                df = pd.DataFrame(formatted_cases)
                st.dataframe(
                    df, 
                    use_container_width=True,
                    column_config={
                        "Test ID": st.column_config.TextColumn("ID", width="small"),
                        "Scenario": st.column_config.TextColumn("Scenario", width="medium"),
                        "Steps": st.column_config.TextColumn("Steps", width="large"),
                        "Risk": st.column_config.TextColumn("Risk", width="small"),
                    }
                )
                
                # Expander for raw JSON
                with st.expander("View Raw JSON"):
                    st.json(raw_cases)

                # Export Options
                st.subheader("3. Export")
                col1, col2 = st.columns(2)
                
                csv = df.to_csv(index=False).encode('utf-8')
                col1.download_button("Download CSV", csv, "tests.csv", "text/csv")
                
                robot_txt = export_to_robot(formatted_cases)
                col2.download_button("Download Robot Framework", robot_txt, "tests.robot", "text/plain")
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
