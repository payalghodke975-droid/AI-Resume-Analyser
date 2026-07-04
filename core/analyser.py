# core/analyser.py
import os
import json
from google import genai
from dotenv import load_dotenv

# Absolute path resolution to locate the local environment profile
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
env_path = os.path.join(project_root, '.env')
load_dotenv(dotenv_path=env_path)

def analyze_resume(resume_text, job_description):
    """
    Direct text analyzer utilizing structured JSON instructions.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is completely missing from your .env file setup.")
        
    client = genai.Client(api_key=api_key)
    
    # 🎯 FIX: We execute the raw string inline directly to prevent variable namespace collisions
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"""
        You are an elite Tech Recruiter, ATS Optimization Specialist, and expert professional resume writer.
        Analyze the provided Resume text against the target Job Description (JD).
        
        Execute a meticulous, section-by-section analysis and rewrite bullet points using Google's X-Y-Z formula: 
        "Accomplished [X], as measured by [Y], by doing [Z]".
        
        You must provide your response strictly in the following JSON schema layout:
        {{
            "overall_metrics": {{
                "ats_score": 85,
                "match_explanation": "A concise 2-sentence summary of overall alignment and suitability."
            }},
            "section_analysis": {{
                "summary_or_objective": {{
                    "status": "Needs Improvement", 
                    "critique": "Critique of the profile summary."
                }},
                "skills_gap": {{
                    "matched_keywords": ["Python"],
                    "missing_keywords": ["Docker"],
                    "critique": "Analysis of technical skills alignment gaps."
                }}
            }},
            "xyz_bullet_enhancer": [
                {{
                    "original": "Original weak bullet point from the resume.",
                    "x_accomplishment": "What was accomplished (X).",
                    "y_measurement": "How it was measured (Y).",
                    "z_action": "What actions were taken (Z).",
                    "full_xyz_bullet": "The finalized combined production-grade bullet string."
                }}
            ]
        }}
        
        Resume Text:
        {resume_text}
        
        Job Description:
        {job_description}
        """,
        config={'response_mime_type': 'application/json'}
    )
    
    return json.loads(response.text)