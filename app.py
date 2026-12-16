
import streamlit as st

from resume_parser import parse_resume
from job_search import search_all_jobs
from job_matcher import rank_jobs
from skill_analyzer import (
    analyze_skill_gaps,
    generate_recommendations
)
from career_assistant import generate_career_response


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Job Match Agent",
    page_icon="🎯",
    layout="wide"
)


# =====================================
# SESSION STATE
# =====================================

DEFAULT_STATE = {
    "resume_data": None,
    "job_results": [],
    "match_results": [],
    "skill_gaps": [],
    "recommendations": [],
    "career_response": ""
}

for key, default_value in DEFAULT_STATE.items():

    if key not in st.session_state:
        st.session_state[key] = default_value


# =====================================
# APPLICATION HEADER
# =====================================

st.title("🎯 AI Job Match Agent")

st.write(
    "Your AI-powered career assistant for discovering "
    "internships and fresher job opportunities."
)

st.caption(
    "Upload Resume | Discover Jobs | Match Skills | "
    "Analyze Skill Gaps | Get AI Career Advice"
)

st.divider()


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🎯 AI Job Match Agent")

st.sidebar.write("Your Career Dashboard")

st.sidebar.subheader("Target Domains")

st.sidebar.write(
    """
    - Software Development
    - Artificial Intelligence
    - Machine Learning
    - Generative AI
    - Cloud Computing
    """
)

st.sidebar.subheader("Job Preferences")

st.sidebar.write(
    """
    - Internships
    - Fresher Jobs
    - India-wide opportunities
    - Remote opportunities
    """
)

if st.sidebar.button("🔄 Reset Dashboard"):

    for key, default_value in DEFAULT_STATE.items():
        st.session_state[key] = default_value

    st.rerun()


# =====================================
# 1. RESUME UPLOAD
# =====================================

st.header("📄 1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"],
    help="Upload your latest text-based PDF resume."
)


if uploaded_file is not None:

    st.success(
        f"Selected Resume: {uploaded_file.name}"
    )

    if st.button(
        "Analyze My Resume",
        type="primary"
    ):

        try:

            with st.spinner("Analyzing your resume..."):

                resume_data = parse_resume(uploaded_file)

                st.session_state.resume_data = resume_data

                # Clear previous analysis
                st.session_state.job_results = []
                st.session_state.match_results = []
                st.session_state.skill_gaps = []
                st.session_state.recommendations = []
                st.session_state.career_response = ""

            st.success(
                "Resume analyzed successfully!"
            )

        except Exception as error:

            st.error(
                f"Resume analysis failed: {error}"
            )


# =====================================
# 2. DISPLAY RESUME SKILLS
# =====================================

if st.session_state.resume_data:

    resume_data = st.session_state.resume_data

    resume_skills = resume_data["skills"]

    st.divider()

    st.header("💻 2. Your Technical Skills")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Skills Identified",
            len(resume_skills)
        )

    with col2:
        st.metric(
            "Resume Status",
            "Analyzed"
        )

    if resume_skills:

        st.write("**Skills detected in your resume:**")

        st.write(", ".join(resume_skills))

    else:

        st.warning(
            "No recognized technical skills were found."
        )

    with st.expander("View Extracted Resume Text"):

        st.text(resume_data["raw_text"])


    # =====================================
    # 3. JOB SEARCH
    # =====================================

    st.divider()

    st.header("🔍 3. Discover Job Opportunities")

    st.write(
        "Search for internship and fresher opportunities "
        "using the Youth4work job search engine."
    )

    if st.button(
        "🚀 Search Matching Jobs",
        type="primary"
    ):

        try:

            with st.spinner(
                "Searching job opportunities... Please wait."
            ):

                jobs = search_all_jobs()

                st.session_state.job_results = jobs

                # Calculate job matching scores
                matches = rank_jobs(
                    resume_skills,
                    jobs
                )

                st.session_state.match_results = matches

                # Analyze missing skills
                gaps = analyze_skill_gaps(
                    resume_skills,
                    jobs
                )

                st.session_state.skill_gaps = gaps

                # Generate learning recommendations
                recommendations = generate_recommendations(
                    gaps
                )

                st.session_state.recommendations = recommendations

                # Clear old AI response
                st.session_state.career_response = ""

            st.success(
                f"Job search completed! "
                f"{len(jobs)} suitable jobs found."
            )

        except Exception as error:

            st.error(
                f"Job search failed: {error}"
            )


    # =====================================
    # 4. JOB MATCHING RESULTS
    # =====================================

    if st.session_state.match_results:

        st.divider()

        st.header("📊 4. Job Matching Results")

        matches = st.session_state.match_results

        total_jobs = len(matches)

        best_match = max(
            item["match_percentage"]
            for item in matches
        )

        average_match = round(
            sum(
                item["match_percentage"]
                for item in matches
            ) / total_jobs,
            2
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Matching Jobs",
            total_jobs
        )

        col2.metric(
            "Best Match",
            f"{best_match}%"
        )

        col3.metric(
            "Average Match",
            f"{average_match}%"
        )

        st.subheader("Ranked Job Opportunities")

        for index, result in enumerate(
            matches,
            start=1
        ):

            job = result["job"]

            score = result["match_percentage"]

            with st.container(border=True):

                st.subheader(
                    f"{index}. {job.get('title', 'Unknown Position')}"
                )

                st.write(
                    f"**Company:** "
                    f"{job.get('company', 'Not available')}"
                )

                st.write(
                    f"**Location:** "
                    f"{job.get('city', 'Not specified')}"
                )

                st.write(
                    f"**Job Type:** "
                    f"{job.get('type', 'Not specified')}"
                )

                st.write(
                    f"**Match Score:** {score}%"
                )

                st.progress(
                    min(score / 100, 1.0)
                )

                st.write(
                    "**Matched Skills:**",
                    ", ".join(result["matched_skills"]) or "None"
                )

                st.write(
                    "**Missing Skills:**",
                    ", ".join(result["missing_skills"]) or "None"
                )

                st.write(
                    f"**Salary:** "
                    f"{job.get('salaryLakhsPerYear', 'Not disclosed')}"
                )

                st.write(
                    f"**Posted:** "
                    f"{job.get('posted', 'Not available')}"
                )

                job_url = job.get("url")

                if job_url:

                    st.link_button(
                        "View Job / Apply",
                        job_url
                    )


    # =====================================
    # 5. SKILL GAP ANALYSIS
    # =====================================

    if st.session_state.job_results:

        st.divider()

        st.header("📚 5. Skill Gap Analysis")

        gaps = st.session_state.skill_gaps

        if gaps:

            st.write(
                "These skills were found in job requirements "
                "but were not detected in your resume."
            )

            for item in gaps:

                st.write(
                    f"🔹 **{item['skill'].upper()}** — "
                    f"Required in {item['job_count']} job(s)"
                )

        else:

            st.success(
                "No missing skills were identified "
                "in the collected job listings."
            )


    # =====================================
    # 6. LEARNING RECOMMENDATIONS
    # =====================================

    if st.session_state.job_results:

        st.divider()

        st.header("🎓 6. Learning Recommendations")

        recommendations = st.session_state.recommendations

        if recommendations:

            for index, item in enumerate(
                recommendations,
                start=1
            ):

                with st.expander(
                    f"{index}. {item['skill'].upper()} "
                    f"({item['job_count']} job listings)"
                ):

                    st.write(
                        item["recommendation"]
                    )

        else:

            st.info(
                "No additional learning recommendations available."
            )


    # =====================================
    # 7. AI CAREER ASSISTANT
    # =====================================

    st.divider()

    st.header("🤖 7. AI Career Assistant")

    st.write(
        "Get personalized career guidance using your resume "
        "and AI-powered recommendations."
    )

    target_role = st.selectbox(
        "Select your target career role",
        [
            "Software Developer",
            "AI/ML Engineer",
            "Python Developer",
            "Cloud Engineer",
            "Data Analyst"
        ]
    )

    assistance_type = st.selectbox(
        "Choose an AI assistance feature",
        [
            "Resume Review",
            "Job-Specific Resume Suggestions",
            "Technical Interview Preparation",
            "HR Interview Preparation",
            "Career Guidance"
        ]
    )

    task_prompts = {

        "Resume Review": (
            "Review this resume. Identify strengths, weaknesses, "
            "ATS improvements and practical suggestions. "
            "Do not invent skills or experience."
        ),

        "Job-Specific Resume Suggestions": (
            "Compare this resume with the selected job. "
            "Suggest truthful resume improvements, relevant skills "
            "to highlight and missing qualifications. "
            "Do not invent experience or skills."
        ),

        "Technical Interview Preparation": (
            "Prepare 10 technical interview questions with answers "
            "for the selected target role. Include fundamentals, "
            "conceptual questions and practical coding questions."
        ),

        "HR Interview Preparation": (
            "Prepare common HR interview questions and professional "
            "sample answers suitable for a fresher."
        ),

        "Career Guidance": (
            "Create a practical learning roadmap for the target role. "
            "Recommend important technical skills, projects and "
            "preparation steps for fresher opportunities."
        )
    }

    job_details = ""

    if assistance_type == "Job-Specific Resume Suggestions":

        matches = st.session_state.match_results

        if matches:

            selected_job_index = st.selectbox(
                "Select a job listing",
                range(len(matches)),
                format_func=lambda i: (
                    matches[i]["job"].get("title", "Unknown")
                    + " - "
                    + matches[i]["job"].get("company", "Unknown")
                )
            )

            selected_result = matches[selected_job_index]

            selected_job = selected_result["job"]

            job_details = f"""
Job Title: {selected_job.get('title', '')}
Company: {selected_job.get('company', '')}
Skills: {selected_job.get('skills', '')}
Match Percentage: {selected_result['match_percentage']}%
Missing Skills: {', '.join(selected_result['missing_skills'])}
"""

        else:

            st.info(
                "Search matching jobs first to use "
                "job-specific resume suggestions."
            )


    if st.button(
        "✨ Generate AI Career Advice",
        type="primary"
    ):

        if (
            assistance_type == "Job-Specific Resume Suggestions"
            and not st.session_state.match_results
        ):

            st.warning(
                "Please search for matching jobs first."
            )

        else:

            try:

                with st.spinner(
                    "AI is analyzing your resume..."
                ):

                    response = generate_career_response(
                        resume_text=resume_data["raw_text"],
                        target_role=target_role,
                        task=task_prompts[assistance_type],
                        job_details=job_details
                    )

                    st.session_state.career_response = response

            except Exception as error:

                st.error(
                    f"Career assistant failed: {error}"
                )


    # =====================================
    # DISPLAY AI RESPONSE
    # =====================================

    if st.session_state.career_response:

        st.subheader("✨ AI Career Recommendations")

        st.markdown(
            st.session_state.career_response
        )

        st.download_button(
            label="📥 Download AI Career Advice",
            data=st.session_state.career_response,
            file_name="career_recommendations.txt",
            mime="text/plain"
        )


# =====================================
# EMPTY STATE
# =====================================

else:

    st.info(
        "Upload your resume and click Analyze My Resume "
        "to start discovering matching opportunities."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI Job Match Agent | Python | Streamlit | "
    "Gemini | Groq | Youth4work"
)


