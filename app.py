# app.py
import streamlit as st
from core.parser import extract_text_from_pdf
from core.analyser import analyze_resume  

# Page layout setup configurations
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 Smart AI Resume Analyzer & ATS Optimizer")
st.write("Align your professional profile seamlessly with target market requirements.")
st.markdown("---")

# Layout creation panels
col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Your Professional Resume")
    uploaded_file = st.file_uploader("Upload your resume in PDF format", type=["pdf"])

with col2:
    st.subheader("2. Target Job Description")
    job_desc = st.text_area("Paste the target job description requirements here...", height=220)

# Render operational triggers
if st.button("Run Deep Profile Analysis", type="primary"):
    if uploaded_file and job_desc:
        with st.spinner("Parsing resume layout and running deep generative evaluation..."):
            try:
                # Process structural binary streams back into printable texts
                file_bytes = uploaded_file.read()
                resume_text = extract_text_from_pdf(file_bytes)
                
                # Fetch raw analytic results dictionary
                results = analyze_resume(resume_text, job_desc)
                
                st.success("Analysis Engine Complete!")
                st.markdown("---")
                
                # --- DISPLAY METRICS HEADER ---
                score = int(results['overall_metrics']['ats_score'])
                
                if score >= 80:
                    st.balloons()
                    st.metric(label="Calculated ATS Matching Score", value=f"{score}/100", delta="Strong Match")
                elif score >= 50:
                    st.metric(label="Calculated ATS Matching Score", value=f"{score}/100", delta="Partial Match", delta_color="inverse")
                else:
                    st.metric(label="Calculated ATS Matching Score", value=f"{score}/100", delta="Low Match", delta_color="inverse")
                    
                st.info(f"**Recruiter Assessment:** {results['overall_metrics']['match_explanation']}")
                st.write("")
                
                # --- TAB VIEW RENDERING LAYOUTS ---
                tab1, tab2 = st.tabs(["🔍 Section-by-Section Analysis", "🚀 Google X-Y-Z Bullet Optimizer"])
                
                with tab1:
                    st.subheader("Section Critique Breakdown")
                    
                    sum_data = results['section_analysis']['summary_or_objective']
                    st.markdown(f"#### Profile Summary / Objective Status: `{sum_data['status']}`")
                    st.write(sum_data['critique'])
                    
                    st.markdown("---")
                    
                    skills_data = results['section_analysis']['skills_gap']
                    st.markdown("#### 🎯 Core Skill & Keyword Matching")
                    st.write(skills_data['critique'])
                    
                    c_match, c_miss = st.columns(2)
                    with c_match:
                        st.markdown("**Found Matching Keywords:**")
                        for kw in skills_data['matched_keywords']:
                            st.success(f"✔️ {kw}")
                    with c_miss:
                        st.markdown("**Missing Essential Keywords:**")
                        for kw in skills_data['missing_keywords']:
                            st.error(f"❌ {kw}")
                            
                with tab2:
                    st.subheader("Google X-Y-Z Bullet Point Optimizations")
                    st.caption("Formula Structure: Accomplished [X], as measured by [Y], by doing [Z]")
                    st.write("")
                    
                    for idx, item in enumerate(results['xyz_bullet_enhancer']):
                        with st.expander(f"Optimize Bullet Point #{idx+1}: \"{item['original'][:50]}...\"", expanded=True):
                            st.markdown(f"**Original Text:** *{item['original']}*")
                            st.markdown(f"🔹 **[X] Accomplishment:** {item['x_accomplishment']}")
                            st.markdown(f"📈 **[Y] Measurement (Metric):** `{item['y_measurement']}`")
                            st.markdown(f"🛠️ **[Z] Execution Action:** {item['z_action']}")
                            st.success(f"**Finalized Production Output:**\n\n{item['full_xyz_bullet']}")
                            
            except Exception as e:
                st.error(f"An unexpected pipeline error occurred: {e}")
                st.info("Ensure that your Gemini API key inside your `.env` file is accurate and valid.")
    else:
        st.error("Please ensure both a resume PDF is uploaded and a job description is pasted to run the analyzer.")