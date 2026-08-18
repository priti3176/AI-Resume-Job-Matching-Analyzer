import re
import streamlit as st
from PyPDF2 import PdfReader
from google import genai

from similarity import calculate_similarity
from skills import get_skill_gap


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Resume & Job Matching Analyzer",
    page_icon="💼",
    layout="wide"
)


# =========================================================
# CUSTOM THEME
# =========================================================

st.markdown(
    """
<style>

/* =====================================================
   MAIN APP
   ===================================================== */

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(0, 229, 255, 0.08),
            transparent 30%
        ),
        radial-gradient(
            circle at 90% 20%,
            rgba(139, 92, 246, 0.08),
            transparent 30%
        ),
        #07111f;

    color: #e8f1f8;
}


.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}


/* =====================================================
   HEADER
   ===================================================== */

.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    margin-bottom: 8px;

    background: linear-gradient(
        90deg,
        #22d3ee,
        #38bdf8,
        #a78bfa
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}


.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 17px;
    margin-bottom: 30px;
}


/* =====================================================
   SECTION HEADINGS
   ===================================================== */

.section-title {
    font-size: 25px;
    font-weight: 750;
    color: #67e8f9;

    margin-top: 25px;
    margin-bottom: 15px;

    padding-bottom: 8px;

    border-bottom: 1px solid rgba(103, 232, 249, 0.25);
}


.section-title-purple {
    font-size: 25px;
    font-weight: 750;
    color: #c4b5fd;

    margin-top: 25px;
    margin-bottom: 15px;

    padding-bottom: 8px;

    border-bottom: 1px solid rgba(196, 181, 253, 0.25);
}


/* =====================================================
   INPUT CARDS
   ===================================================== */

.input-card {
    background: rgba(15, 31, 52, 0.85);

    border: 1px solid rgba(103, 232, 249, 0.18);

    border-radius: 16px;

    padding: 20px;

    min-height: 120px;

    box-shadow:
        0 8px 30px rgba(0, 0, 0, 0.25);
}


.input-card h3 {
    color: #67e8f9;
    margin-top: 0;
}


.input-card p {
    color: #cbd5e1;
}


/* =====================================================
   SCORE CARD
   ===================================================== */

.score-card {
    background:
        linear-gradient(
            135deg,
            rgba(8, 47, 73, 0.95),
            rgba(30, 41, 59, 0.95)
        );

    border: 1px solid rgba(34, 211, 238, 0.35);

    border-radius: 20px;

    padding: 28px;

    text-align: center;

    box-shadow:
        0 10px 35px rgba(0, 0, 0, 0.3);
}


.score-label {
    color: #67e8f9;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 5px;
}


.score-number {
    font-size: 48px;
    font-weight: 800;

    background: linear-gradient(
        90deg,
        #22d3ee,
        #a78bfa
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}


/* =====================================================
   STAT CARDS - RESUME OVERVIEW
   ===================================================== */

.stat-card {
    background: rgba(15, 31, 52, 0.85);

    border: 1px solid rgba(103, 232, 249, 0.20);

    border-radius: 14px;

    padding: 18px;

    text-align: center;

    box-shadow:
        0 5px 20px rgba(0, 0, 0, 0.18);
}


.stat-title {
    color: #67e8f9;

    font-size: 15px;

    font-weight: 700;

    letter-spacing: 0.3px;
}


.stat-value {
    color: #22d3ee;

    font-size: 30px;

    font-weight: 800;

    margin-top: 6px;

    text-shadow:
        0 0 12px rgba(34, 211, 238, 0.25);
}


/* =====================================================
   SKILLS
   ===================================================== */

.skill-card {
    background: rgba(15, 31, 52, 0.75);

    border-radius: 10px;

    padding: 9px 13px;

    margin-bottom: 8px;

    border-left: 3px solid #22d3ee;

    color: #dbeafe;
}


.missing-card {
    background: rgba(15, 31, 52, 0.75);

    border-radius: 10px;

    padding: 9px 13px;

    margin-bottom: 8px;

    border-left: 3px solid #a78bfa;

    color: #e9d5ff;
}


/* =====================================================
   AI ANALYSIS
   ===================================================== */

.analysis-box {
    background: rgba(15, 31, 52, 0.72);

    border: 1px solid rgba(167, 139, 250, 0.20);

    border-radius: 16px;

    padding: 25px;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.20);
}


/* =====================================================
   AI ANALYSIS HEADINGS
   ===================================================== */

.analysis-box h2,
.analysis-box h3,
.analysis-box h4 {
    color: #c4b5fd;
}


.analysis-box strong {
    color: #67e8f9;
}


/* =====================================================
   INTERVIEW QUESTIONS
   ===================================================== */

.question-card {
    background:
        linear-gradient(
            135deg,
            rgba(30, 27, 75, 0.80),
            rgba(15, 31, 52, 0.80)
        );

    border: 1px solid rgba(167, 139, 250, 0.25);

    border-radius: 12px;

    padding: 15px 18px;

    margin-bottom: 10px;

    color: #e2e8f0;

    line-height: 1.6;
}


.question-card strong {
    color: #67e8f9;
}


/* =====================================================
   BUTTONS
   ===================================================== */

.stButton > button {
    background:
        linear-gradient(
            90deg,
            #0891b2,
            #7c3aed
        );

    color: white;

    border: none;

    border-radius: 10px;

    font-weight: 700;

    padding: 10px 20px;

    transition: all 0.25s ease;
}


.stButton > button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 8px 25px rgba(34, 211, 238, 0.25);
}


/* =====================================================
   DOWNLOAD BUTTON
   ===================================================== */

.stDownloadButton > button {

    background:
        linear-gradient(
            90deg,
            #0f766e,
            #0891b2
        );

    color: white;

    border: none;

    border-radius: 10px;

    font-weight: 700;

    padding: 12px 20px;
}


.stDownloadButton > button:hover {

    box-shadow:
        0 8px 25px rgba(20, 184, 166, 0.25);

    transform: translateY(-2px);
}


/* =====================================================
   FILE UPLOADER
   ===================================================== */

[data-testid="stFileUploader"] {

    background: rgba(15, 31, 52, 0.7);

    border: 1px dashed rgba(103, 232, 249, 0.35);

    border-radius: 14px;

    padding: 10px;
}


/* =====================================================
   TEXT AREA
   ===================================================== */

.stTextArea textarea {

    background-color: #0b1729 !important;

    color: #e2e8f0 !important;

    border: 1px solid rgba(103, 232, 249, 0.25) !important;

    border-radius: 12px !important;
}


/* =====================================================
   PROGRESS BAR
   ===================================================== */

.stProgress > div > div > div > div {

    background:
        linear-gradient(
            90deg,
            #22d3ee,
            #8b5cf6
        );
}


/* =====================================================
   FOOTER
   ===================================================== */

.footer {

    text-align: center;

    color: #64748b;

    font-size: 13px;

    padding-top: 25px;
}


/* =====================================================
   HIDE STREAMLIT BRANDING
   ===================================================== */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

</style>
""",
    unsafe_allow_html=True
)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">'
    '💼 AI Resume & Job Matching Analyzer'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered resume screening, skill gap analysis, '
    'and personalized interview preparation'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# GEMINI CONFIGURATION
# =========================================================

try:

    API_KEY = st.secrets["GEMINI_API_KEY"]

    client = genai.Client(
        api_key=API_KEY
    )

except Exception:

    st.error(
        "⚠️ Gemini API configuration is missing or invalid."
    )

    st.info(
        "Please check your .streamlit/secrets.toml file."
    )

    st.stop()


# =========================================================
# INPUT SECTION
# =========================================================

st.markdown(
    '<div class="section-title">📥 Input Details</div>',
    unsafe_allow_html=True
)


col1, col2 = st.columns(2)


with col1:

    st.markdown(
        """
        <div class="input-card">
            <h3>📄 Resume</h3>
            <p>Upload your resume in PDF format.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    resume_file = st.file_uploader(
        "Choose Resume PDF",
        type=["pdf"],
        label_visibility="collapsed"
    )


with col2:

    st.markdown(
        """
        <div class="input-card">
            <h3>💼 Job Description</h3>
            <p>Paste the job description you want to analyze.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Job Description",
        height=180,
        placeholder="Paste the complete job description here...",
        label_visibility="collapsed"
    )


# =========================================================
# ANALYZE BUTTON
# =========================================================

if st.button(
    "🔍 Analyze Resume",
    use_container_width=True,
    type="primary"
):

    # =====================================================
    # VALIDATION
    # =====================================================

    if resume_file is None:

        st.error(
            "❌ Please upload a resume PDF."
        )

        st.stop()


    if not job_description.strip():

        st.error(
            "❌ Please enter a job description."
        )

        st.stop()


    # =====================================================
    # PDF EXTRACTION
    # =====================================================

    with st.spinner(
        "📄 Extracting resume text..."
    ):

        try:

            reader = PdfReader(
                resume_file
            )

            resume_text = ""

            for page in reader.pages:

                text = page.extract_text()

                if text:

                    resume_text += text + "\n"

            resume_text = resume_text.strip()


        except Exception as e:

            st.error(
                "❌ Unable to read the uploaded PDF."
            )

            st.exception(e)

            st.stop()


    # =====================================================
    # VALIDATE EXTRACTED TEXT
    # =====================================================

    if not resume_text:

        st.error(
            "❌ No readable text was found in this PDF."
        )

        st.info(
            "Please upload a text-based resume PDF."
        )

        st.stop()


    # =====================================================
    # CALCULATE SIMILARITY
    # =====================================================

    with st.spinner(
        "📊 Calculating resume-job similarity..."
    ):

        try:

            match_score = calculate_similarity(
                resume_text,
                job_description
            )

        except Exception as e:

            st.error(
                "❌ Unable to calculate resume-job similarity."
            )

            st.exception(e)

            st.stop()


    # =====================================================
    # SKILL ANALYSIS
    # =====================================================

    with st.spinner(
        "🔎 Identifying skills..."
    ):

        try:

            (
                matching_skills,
                missing_skills,
                resume_skills,
                job_skills
            ) = get_skill_gap(
                resume_text,
                job_description
            )

        except Exception as e:

            st.error(
                "❌ Unable to analyze skills."
            )

            st.exception(e)

            st.stop()


    # =====================================================
    # GEMINI PROMPT
    # =====================================================

    prompt = f"""
You are an expert technical recruiter and career advisor.

Analyze the candidate's resume against the provided job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

NLP MATCH SCORE:
{match_score}%

MATCHING SKILLS:
{", ".join(matching_skills) if matching_skills else "None"}

MISSING SKILLS:
{", ".join(missing_skills) if missing_skills else "None"}

IMPORTANT OUTPUT RULES:

- Do NOT use HTML.
- Do NOT use <div>, <span>, or any HTML tags.
- Do NOT use code blocks.
- Use normal Markdown headings and bullet points.
- Do not create empty numbered lines.
- Generate exactly 10 interview questions.
- Do not invent qualifications, experience, education, internships, skills,
  certifications, or projects that are not present in the resume.
- Keep the analysis realistic and concise.

Use EXACTLY these sections:

## 1. Job Match Analysis

Explain what the NLP match score indicates.

## 2. Experience Summary

Summarize the candidate's relevant experience.

## 3. Education

Summarize the candidate's educational background.

## 4. Projects

List relevant projects and explain their relevance to the job.

## 5. Candidate Strengths

List the strongest qualifications relevant to the role.

## 6. Weaknesses

Identify important weaknesses or areas where the resume does not
sufficiently demonstrate the job requirements.

## 7. Skill Gaps

Explain the most important technical or knowledge gaps.

## 8. Recommended Learning

Give practical learning recommendations.

## 9. Interview Focus

List the most important technical topics to prepare.

## 10. Interview Questions

Generate exactly 10 technical interview questions based specifically
on the resume and job description.

Write them exactly like:

1. Question
2. Question
3. Question
4. Question
5. Question
6. Question
7. Question
8. Question
9. Question
10. Question
"""


    # =====================================================
    # GEMINI AI ANALYSIS
    # =====================================================

    with st.spinner(
        "🤖 Generating AI analysis..."
    ):

        try:

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            ai_analysis = response.text.strip()


        except Exception as e:

            st.error(
                "❌ Gemini AI analysis failed."
            )

            st.exception(e)

            st.stop()


    # =====================================================
    # CLEAN GEMINI OUTPUT
    # =====================================================

    # Remove HTML tags
    ai_analysis = re.sub(
        r"<[^>]+>",
        "",
        ai_analysis
    )


    # Remove code fences
    ai_analysis = re.sub(
        r"```(?:markdown|text)?",
        "",
        ai_analysis,
        flags=re.IGNORECASE
    )

    ai_analysis = ai_analysis.replace(
        "```",
        ""
    )


    # Remove empty numbered lines
    ai_analysis = re.sub(
        r"(?m)^\s*\d+\.\s*$",
        "",
        ai_analysis
    )


    # =====================================================
    # SUCCESS MESSAGE
    # =====================================================

    st.success(
        "✅ Resume analysis completed successfully!"
    )


    # =====================================================
    # MATCH SCORE
    # =====================================================

    st.markdown(
        '<div class="section-title">'
        '🎯 Resume–Job Match Score'
        '</div>',
        unsafe_allow_html=True
    )


    score_col1, score_col2, score_col3 = st.columns(
        [1, 2, 1]
    )


    with score_col2:

        # IMPORTANT:
        # The score card contains ONLY the actual HTML.
        # It will NOT be printed as text.

        score_html = f"""
        <div class="score-card">
            <div class="score-label">NLP Match Score</div>
            <div class="score-number">{match_score}%</div>
        </div>
        """

        st.markdown(
            score_html,
            unsafe_allow_html=True
        )


        st.progress(
            min(match_score / 100, 1.0)
        )


        if match_score >= 75:

            st.success(
                "🟢 Strong resume-job alignment"
            )

        elif match_score >= 50:

            st.warning(
                "🟡 Moderate resume-job alignment"
            )

        else:

            st.info(
                "🔵 Low initial text similarity — "
                "review the skill gaps below."
            )


    # =====================================================
    # SKILL ANALYSIS
    # =====================================================

    st.markdown(
        '<div class="section-title">'
        '🛠️ Skill Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    skill_col1, skill_col2 = st.columns(2)


    # =====================================================
    # MATCHING SKILLS
    # =====================================================

    with skill_col1:

        st.markdown(
            "### 🟢 Matching Skills"
        )


        if matching_skills:

            for skill in matching_skills:

                # Escape HTML-sensitive characters
                safe_skill = (
                    str(skill)
                    .replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                )

                st.markdown(
                    f"""
                    <div class="skill-card">
                        ✓ {safe_skill}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "No matching skills detected."
            )


    # =====================================================
    # MISSING SKILLS
    # =====================================================

    with skill_col2:

        st.markdown(
            "### 🟣 Missing Skills"
        )


        if missing_skills:

            for skill in missing_skills:

                safe_skill = (
                    str(skill)
                    .replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                )

                st.markdown(
                    f"""
                    <div class="missing-card">
                        ✗ {safe_skill}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.success(
                "No major missing skills detected."
            )


    # =====================================================
    # RESUME OVERVIEW
    # =====================================================

    st.markdown(
        '<div class="section-title">'
        '📄 Resume Overview'
        '</div>',
        unsafe_allow_html=True
    )


    resume_word_count = len(
        resume_text.split()
    )

    jd_word_count = len(
        job_description.split()
    )


    stat_col1, stat_col2, stat_col3 = st.columns(3)


    # =====================================================
    # RESUME WORDS
    # =====================================================

    with stat_col1:

        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-title">Resume Words</div>
                <div class="stat-value">{resume_word_count}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # =====================================================
    # JD WORDS
    # =====================================================

    with stat_col2:

        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-title">JD Words</div>
                <div class="stat-value">{jd_word_count}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # =====================================================
    # SKILLS MATCHED
    # =====================================================

    with stat_col3:

        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-title">Skills Matched</div>
                <div class="stat-value">{len(matching_skills)}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    # =====================================================
    # AI ANALYSIS
    # =====================================================

    st.markdown(
        '<div class="section-title-purple">'
        '🤖 AI Resume Analysis'
        '</div>',
        unsafe_allow_html=True
    )


    # =====================================================
    # SPLIT INTERVIEW QUESTIONS
    # =====================================================

    interview_marker = re.search(
        r"(?:#{0,3}\s*)?10\.\s*Interview Questions",
        ai_analysis,
        flags=re.IGNORECASE
    )


    if interview_marker:

        main_analysis = ai_analysis[
            :interview_marker.start()
        ]

        interview_text = ai_analysis[
            interview_marker.end():
        ]

    else:

        main_analysis = ai_analysis

        interview_text = ""


    # =====================================================
    # REMOVE ACCIDENTAL INTERVIEW HEADING
    # =====================================================

    main_analysis = re.sub(
        r"#{0,6}\s*10\.\s*Interview Questions\s*",
        "",
        main_analysis,
        flags=re.IGNORECASE
    )


    # =====================================================
    # DISPLAY MAIN AI ANALYSIS
    # =====================================================

    with st.container(border=True):

        st.markdown(
            main_analysis
        )


    # =====================================================
    # INTERVIEW PREPARATION
    # =====================================================

    st.markdown(
        '<div class="section-title-purple">'
        '🎯 Interview Preparation'
        '</div>',
        unsafe_allow_html=True
    )


    st.info(
        "These questions are generated specifically "
        "from the uploaded resume and job description."
    )


    # =====================================================
    # EXTRACT QUESTIONS
    # =====================================================

    question_pattern = re.compile(
        r"(?m)^\s*(\d{1,2})[\.\)]\s*(.+?)(?=\n\s*\d{1,2}[\.\)]|\Z)",
        re.DOTALL
    )


    questions = []


    for match in question_pattern.finditer(
        interview_text
    ):

        question = match.group(2).strip()


        question = re.sub(
            r"\s+",
            " ",
            question
        )


        if question:

            questions.append(
                question
            )


    # Keep exactly 10
    questions = questions[:10]


    # =====================================================
    # DISPLAY QUESTIONS
    # =====================================================

    if questions:

        for index, question in enumerate(
            questions,
            start=1
        ):

            safe_question = (
                question
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )

            st.markdown(
                f"""
                <div class="question-card">
                    <strong>{index}.</strong>
                    {safe_question}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:

        st.warning(
            "Interview questions could not be separated "
            "from the AI response."
        )


    # =====================================================
    # DOWNLOAD REPORT
    # =====================================================

    st.markdown(
        '<div class="section-title">'
        '📥 Download Analysis Report'
        '</div>',
        unsafe_allow_html=True
    )


    report = f"""
AI RESUME & JOB MATCHING ANALYZER
=================================

RESUME-JOB MATCH SCORE
----------------------
NLP Match Score: {match_score}%


RESUME OVERVIEW
---------------
Resume Words: {resume_word_count}
JD Words: {jd_word_count}
Skills Matched: {len(matching_skills)}


MATCHING SKILLS
---------------
"""


    if matching_skills:

        for skill in matching_skills:

            report += (
                f"✓ {skill}\n"
            )

    else:

        report += (
            "None detected.\n"
        )


    report += """

MISSING SKILLS
--------------
"""


    if missing_skills:

        for skill in missing_skills:

            report += (
                f"✗ {skill}\n"
            )

    else:

        report += (
            "No major missing skills detected.\n"
        )


    report += f"""

AI RESUME ANALYSIS
------------------

{main_analysis}


INTERVIEW QUESTIONS
-------------------
"""


    if questions:

        for index, question in enumerate(
            questions,
            start=1
        ):

            report += (
                f"{index}. {question}\n"
            )

    else:

        report += (
            "Interview questions could not be extracted.\n"
        )


    report += """

=================================
END OF ANALYSIS
=================================
"""


    st.download_button(
        label="📥 Download Analysis Report",
        data=report,
        file_name="AI_Resume_Analysis_Report.txt",
        mime="text/plain",
        use_container_width=True
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        💼 AI Resume & Job Matching Analyzer
        <br>
        Python • Streamlit • NLP • TF-IDF • Cosine Similarity • Google Gemini AI
    </div>
    """,
    unsafe_allow_html=True
)