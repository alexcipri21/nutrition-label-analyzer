import streamlit as st
from agents.vision import VisionAgent
from agents.nutrition import NutritionAgent
from agents.coach import CoachAgent
import os

st.set_page_config(
    page_title="AI Nutrition Analyzer",
    page_icon="🥪",
    layout="wide"
)

st.title("🥪 AI Nutrition Label Analyzer")
st.markdown("---")

HF_TOKEN = st.secrets["HF_TOKEN"]

with st.sidebar:
    st.header("Configuration")
    uploaded_file = st.file_uploader("Upload nutrition facts label", type=["jpg", "jpeg", "png"])

    st.markdown("---")
    st.markdown("""
    ### Instructions:
    1. Upload a clear image of the nutrition table.
    2. Evaluation is processed automatically.
    3. Review the clinical analysis and training verdict below.
    """)

    if st.button("Clear Cache"):
        st.cache_data.clear()
        st.rerun()

col1, col2 = st.columns([1, 1.2])

if uploaded_file is not None:
    temp_path = "temp_image.jpg"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with col1:
        st.subheader("Source Image")
        st.image(uploaded_file, width='stretch')

    with col2:
        st.subheader("Analysis Reports")

        with st.spinner("Analyzing nutrition label and compiling expert reports..."):
            vision = VisionAgent(HF_TOKEN)
            nutrition_dict = vision.extract_nutrition_label(temp_path)

            if "error" in nutrition_dict:
                st.error(nutrition_dict["error"])
                st.stop()

            raw_nutrition_text = nutrition_dict.get("raw_text", "")

            nutrition = NutritionAgent(HF_TOKEN)
            nutrition_info = nutrition.get_calories(raw_nutrition_text)

            coach = CoachAgent(HF_TOKEN)
            advice = coach.critique_meal(nutrition_info)

        st.caption("✅ Analysis complete. Reports are ready below.")
        st.markdown("### Evaluation Results")

        tab1, tab2 = st.tabs(["🔬 Macro breakdown", "🪖 Coach feedback"])

        with tab1:
            st.markdown(nutrition_info)

        with tab2:
            st.markdown(advice)

else:
    with col1:
        st.info("Awaiting image upload to begin scanning.")
    with col2:
        st.subheader("Analysis Reports")

if os.path.exists("temp_image.jpg") and uploaded_file is None:
    os.remove("temp_image.jpg")