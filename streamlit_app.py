import streamlit as st
from scripts.extractor import text_from_pdf
from scripts.processor import parse_resume
import pandas as pd

# Simple role → expected skills mapping for skill-based scoring
ROLE_SKILLS = {
    "software developer": [
        "Python", "Java", "SQL", "Git", "OOP", "APIs", "HTML", "CSS", "JavaScript"
    ],
    "data scientist": [
        "Python", "Machine Learning", "Pandas", "NumPy", "scikit-learn", "Statistics", "SQL"
    ],
    "data analyst": [
        "SQL", "Excel", "Python", "Pandas", "Data Visualization"
    ],
    "web developer": [
        "HTML", "CSS", "JavaScript", "React", "Node", "Git"
    ],
    "machine learning engineer": [
        "Python", "Machine Learning", "scikit-learn", "TensorFlow", "PyTorch", "MLOps"
    ],
}

# Set Page Config
st.set_page_config(page_title="AI Resume Parser", page_icon="📄")

st.title("📄 AI Resume Parser & Skill Matcher")
st.markdown("Upload a resume and enter a Target Role to see the match score.")

# --- UI Layout: Two Columns for Inputs ---
col_input1, col_input2 = st.columns(2)

with col_input1:
    uploaded_file = st.file_uploader("1. Choose a Resume (PDF)", type="pdf")

with col_input2:
    target_role = st.text_input("2. Enter the Target Role (e.g., Software Developer)")

# --- Main Processing Logic ---
if uploaded_file is not None:
    # Use a loading spinner for better UX
    with st.spinner('AI is analyzing your resume...'):
        
        # Step 1: Text Extraction (Handles Streamlit's file-like object)
        raw_text = text_from_pdf(uploaded_file) 
        
        # Step 2: NLP Processing for Name, Email, and Skills
        results = parse_resume(raw_text)
        
        # Step 3: Display Parser Results
        st.success("Analysis Complete!")
        
        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.subheader("Personal Details")
            st.write(f"**Name:** {results['Name']}")
            st.write(f"**Email:** {results['Email']}")
            
        with res_col2:
            st.subheader("Technical Skills")
            skills_list = results["Skills"] if isinstance(results.get("Skills"), list) else [s.strip() for s in str(results.get("Skills", "")).split(",") if s.strip()]
            st.write(skills_list)

        # --- Step 4: Scoring Logic (Runs only if Target Role is provided) ---
        if target_role:
            st.divider()
            st.subheader("🎯 Role Match Score")

            # Skill-based score if we have a mapping; else fallback to text similarity
            role_key = target_role.strip().lower()
            required_skills = ROLE_SKILLS.get(role_key)

            if required_skills:
                candidate_skills = {s.lower() for s in skills_list}
                required_set = {s.lower() for s in required_skills}
                overlap = candidate_skills.intersection(required_set)
                match_percentage = (len(overlap) / len(required_set)) * 100 if required_set else 0.0
                st.metric(label="Match Score", value=f"{match_percentage:.2f}%")

                if overlap:
                    st.write("Matched skills:", sorted(list(overlap)))
                missing = sorted(list(required_set - candidate_skills))
                if missing:
                    st.info("Consider adding:")
                    st.write(missing)
            else:
                # Fallback: simple text similarity between resume and the role string
                try:
                    from sklearn.feature_extraction.text import CountVectorizer
                    from sklearn.metrics.pairwise import cosine_similarity

                    text_list = [raw_text, target_role]
                    cv = CountVectorizer()
                    count_matrix = cv.fit_transform(text_list)
                    match_percentage = cosine_similarity(count_matrix)[0][1] * 100
                    st.metric(label="Match Score", value=f"{match_percentage:.2f}%")
                    st.caption("Role not recognized—used basic text similarity.")
                except ModuleNotFoundError:
                    st.error("Text similarity fallback requires scikit-learn. Install it with: pip install scikit-learn")
        else:
            st.info("💡 Pro-tip: Enter a Target Role above to see your match score!")

        # Optional: Show the raw text
        with st.expander("See extracted raw text"):
            st.text(raw_text)