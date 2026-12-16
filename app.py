
import streamlit as st

from resume_parser import parse_resume


# Page configuration
st.set_page_config(
    page_title="AI Job Match Agent",
    page_icon="🎯",
    layout="wide"
)


# Application heading
st.title("🎯 AI Job Match Agent")

st.write(
    "Upload your resume to discover job opportunities "
    "that match your skills and qualifications."
)

st.divider()


# Resume upload section
st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume (PDF)",
    type=["pdf"],
    help="Upload your latest resume in PDF format."
)


if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Analyze My Resume", type="primary"):

        try:
            with st.spinner("Analyzing your resume..."):

                resume_data = parse_resume(uploaded_file)

            st.success("Resume analyzed successfully!")

            # Display extracted skills
            st.subheader("💻 Technical Skills")

            skills = resume_data["skills"]

            if skills:
                st.write(", ".join(skills))
                st.metric("Skills Identified", len(skills))
            else:
                st.warning(
                    "No recognized technical skills were found."
                )

            # Display complete resume text
            with st.expander("View Extracted Resume Text"):
                st.text(resume_data["raw_text"])

        except Exception as error:
            st.error(f"Resume analysis failed: {error}")


else:
    st.info("Please upload a PDF resume to get started.")


st.divider()

st.caption(
    "AI Job Match Agent | Resume analysis and job matching"
)
