import streamlit as st

# --- PAGE SETUP ---
st.set_page_config(page_title="AI SmartFlow Workspace", layout="wide")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    h1 { color: #2e4053; }
    .stButton>button { background-color: #2e4053; color: white; border-radius: 8px; }
    .reportview-container .main .block-container { padding-top: 2rem; }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ AI SmartFlow Workspace")
st.write("Optimizing workplace efficiency through intelligent automation.")

# --- LAYOUT: 3 PILLARS ---
col1, col2, col3 = st.columns(3)

with col1:
    st.header("📧 Email Engine")
    st.info("Draft professional correspondence.")
    email_type = st.selectbox("Purpose", ["Job Application", "Project Update", "Meeting Request"])
    tone = st.radio("Tone", ["Formal", "Persuasive"], key="email_tone")
    if st.button("Generate Draft"):
        st.code(f"Subject: {email_type} Entry\n\nDear Hiring Manager,\n\nI am writing to express my interest...")

with col2:
    st.header("📅 Workflow Planner")
    st.info("Prioritize your daily goals.")
    goals = st.text_area("List your goals for today:", "1. Research AI trends\n2. Update LinkedIn\n3. Review project specs")
    if st.button("Optimize Schedule"):
        st.success("Plan Generated:")
        st.write("**09:00 - 11:00:** High Focus: Research AI trends")
        st.write("**11:00 - 12:00:** Admin: Update LinkedIn")
        st.write("**14:00 - 15:30:** Review project specs")

with col3:
    st.header("🔬 Content Synthesizer")
    st.info("Simplify complex information.")
    long_text = st.text_area("Paste long text/job description here:")
    if st.button("Summarize Now"):
        st.warning("Key Insights:")
        st.write("- Focus on ICT Business Analysis skills.")
        st.write("- Requires 3+ years experience in retail/banking.")
        st.write("- Strong emphasis on problem-solving.")

# --- FOOTER ---
st.divider()
st.caption("AI SmartFlow Workspace | Designed for AI Skill Accelerator Submission 2026")
