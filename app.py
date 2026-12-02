
import streamlit as st
import pandas as pd
import plotly.express as px

from resume_parser import extract_resume_text
from matching_engine import analyze_match


st.set_page_config(
    page_title="HireLens AI",
    page_icon="🎯",
    layout="wide"
)


st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
    }

    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
    }

    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #172554;
    }

    .sub-title {
        color: #64748b;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)


# HEADER

st.markdown(
    '<div class="main-title">🎯 HireLens AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Intelligent Resume Screening & Job Matching Platform</div>',
    unsafe_allow_html=True
)

st.divider()


# SIDEBAR

with st.sidebar:

    st.title("Recruiter Panel")

    st.write("Configure your screening process.")

    st.info(
        "Upload a job description and candidate resumes "
        "to begin automated screening."
    )

    st.caption("HireLens AI | Resume Intelligence")


# JOB DESCRIPTION

st.subheader("1. Job Description")

job_description = st.text_area(
    "Enter the complete job description",
    height=200,
    placeholder="Paste the job description here..."
)


# RESUME UPLOAD

st.subheader("2. Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF or DOCX resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

st.caption(
    "Multiple resumes can be uploaded simultaneously."
)


# SCREENING BUTTON

if st.button(
    "🚀 Start AI Screening",
    type="primary",
    use_container_width=True
):

    if not job_description.strip():

        st.error("Please enter a job description.")

    elif not uploaded_files:

        st.error("Please upload at least one resume.")

    else:

        results = []

        progress = st.progress(0)

        status = st.empty()

        total_files = len(uploaded_files)

        for index, file in enumerate(uploaded_files):

            status.write(
                f"Processing {file.name}..."
            )

            try:

                resume_text = extract_resume_text(file)

                analysis = analyze_match(
                    job_description,
                    resume_text
                )

                similarity = analysis["similarity_score"]

                skill_score = analysis["skill_match_percentage"]

                overall_score = round(
                    (similarity * 0.5) +
                    (skill_score * 0.5),
                    2
                )

                results.append({

                    "Candidate": file.name,

                    "Matching Score": overall_score,

                    "Text Similarity": similarity,

                    "Skill Match": skill_score,

                    "Matched Skills": ", ".join(
                        analysis["matched_skills"]
                    ),

                    "Missing Skills": ", ".join(
                        analysis["missing_skills"]
                    ),

                    "Required Skills": ", ".join(
                        analysis["required_skills"]
                    ),

                    "Candidate Skills": ", ".join(
                        analysis["candidate_skills"]
                    )

                })

            except Exception as error:

                st.warning(
                    f"Could not process {file.name}: {error}"
                )

            progress.progress(
                (index + 1) / total_files
            )

        status.empty()

        if results:

            df = pd.DataFrame(results)

            df = df.sort_values(
                by="Matching Score",
                ascending=False
            ).reset_index(drop=True)

            df.insert(
                0,
                "Rank",
                range(1, len(df) + 1)
            )

            st.session_state["results"] = df

            st.session_state["screened"] = True

        else:

            st.error(
                "No resumes could be processed successfully."
            )


# RESULTS DASHBOARD

if st.session_state.get("screened", False):

    df = st.session_state["results"]

    st.divider()

    st.subheader("3. Screening Results")

    total_candidates = len(df)

    average_score = round(
        df["Matching Score"].mean(),
        2
    )

    top_score = round(
        df["Matching Score"].max(),
        2
    )

    strong_matches = len(
        df[df["Matching Score"] >= 70]
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Candidates",
        total_candidates
    )

    col2.metric(
        "Average Match",
        f"{average_score}%"
    )

    col3.metric(
        "Highest Match",
        f"{top_score}%"
    )

    col4.metric(
        "Strong Matches",
        strong_matches
    )

    st.divider()

    # CANDIDATE RANKING

    st.subheader("Candidate Ranking")

    display_df = df[
        [
            "Rank",
            "Candidate",
            "Matching Score",
            "Text Similarity",
            "Skill Match"
        ]
    ]

    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )

    # MATCHING CHART

    st.subheader("Candidate Match Comparison")

    chart = px.bar(
        df,
        x="Candidate",
        y="Matching Score",
        color="Matching Score",
        color_continuous_scale="Blues",
        text="Matching Score",
        title="Candidate Matching Scores"
    )

    chart.update_layout(
        yaxis_range=[0, 100],
        xaxis_title="Candidate",
        yaxis_title="Matching Score (%)"
    )

    st.plotly_chart(
        chart,
        use_container_width=True
    )

    st.divider()

    # INDIVIDUAL CANDIDATE ANALYSIS

    st.subheader("Candidate Skill Analysis")

    selected_candidate = st.selectbox(
        "Select a candidate",
        df["Candidate"].tolist()
    )

    candidate = df[
        df["Candidate"] == selected_candidate
    ].iloc[0]

    st.markdown(
        f"### {selected_candidate}"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Overall Matching Score",
            f"{candidate['Matching Score']}%"
        )

        st.write("✅ Matched Skills")

        if candidate["Matched Skills"]:

            for skill in candidate["Matched Skills"].split(", "):

                st.success(skill)

        else:

            st.write("No matched skills detected.")

    with col2:

        st.metric(
            "Skill Match Percentage",
            f"{candidate['Skill Match']}%"
        )

        st.write("⚠️ Missing Skills")

        if candidate["Missing Skills"]:

            for skill in candidate["Missing Skills"].split(", "):

                st.warning(skill)

        else:

            st.success("No missing recognized skills.")

    st.divider()

    # EXPORT REPORT

    st.subheader("Export Screening Report")

    csv_data = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="HireLens_AI_Screening_Report.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.caption(
        "Matching scores are algorithmic text and skill "
        "similarity indicators, not hiring recommendations."
    )
