import re
import streamlit as st
import requests

from frontend.utils.export_utils import (
    generate_pdf,
    generate_txt,
)

BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Resume Intelligence Platform",
    layout="wide"
)

# -----------------------------
# SESSION STATE
# -----------------------------

default_states = {
    "analysis_result": "",
    "rewrite_result": "",
    "interview_result": "",
    "resume_text": "",
    "jd_text": "",
}

for key, value in default_states.items():

    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------
# PAGE HEADER
# -----------------------------

st.title(
    "AI Resume Intelligence Platform"
)

# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:

    st.header("Navigation")

    page = st.radio(
        "Go To",
        [
            "Resume Match & Rewrite",
            "Interview Preparation",
        ]
    )

    st.divider()

    st.header("Provider Presets")

    provider_preset = st.selectbox(
        "Select Provider",
        [
            "OpenAI",
            "Groq",
            "OpenRouter",
            "TogetherAI",
            "Ollama",
            "Custom",
        ]
    )

    provider_urls = {
        "OpenAI": "https://api.openai.com/v1",
        "Groq": "https://api.groq.com/openai/v1",
        "OpenRouter": "https://openrouter.ai/api/v1",
        "TogetherAI": "https://api.together.xyz/v1",
        "Ollama": "http://localhost:11434/v1",
        "Custom": "",
    }

    base_url = st.text_input(
        "Base URL",
        value=provider_urls[
            provider_preset
        ]
    )

    api_key = st.text_input(
        "API Key",
        type="password"
    )

    model = st.text_input(
        "Model",
        value="gpt-4o-mini"
    )

llm_config = {
    "provider": provider_preset,
    "base_url": base_url,
    "api_key": api_key,
    "model": model,
}


# -----------------------------
# HELPERS
# -----------------------------

def validate_inputs(
    resume,
    jd,
    api_key,
):

    if not resume.strip():

        st.error(
            "Resume is required"
        )

        return False

    if not jd.strip():

        st.error(
            "Job description is required"
        )

        return False

    ollama_selected = (
        provider_preset == "Ollama"
    )

    if (
        not ollama_selected
        and not api_key.strip()
    ):

        st.error(
            "API key is required"
        )

        return False

    return True


def extract_match_score(text):

    match = re.search(
        r"(\d{1,3})%",
        text
    )

    if match:

        score = int(
            match.group(1)
        )

        return score

    return None


def get_match_decision(score):

    if score is None:
        return (
            "Unable to determine",
            "⚪"
        )

    if score >= 80:
        return (
            "Strong Match - Apply",
            "🟢"
        )

    if score >= 65:
        return (
            "Moderate Match - Can Apply",
            "🟡"
        )

    if score >= 50:
        return (
            "Weak Match - Apply Carefully",
            "🟠"
        )

    return (
        "Low Match - Probably Irrelevant",
        "🔴"
    )


def show_match_banner(text):

    score = extract_match_score(
        text
    )

    decision, emoji = (
        get_match_decision(score)
    )

    if score is not None:

        st.success(
            f"""
            {emoji} Match Score: {score}%

            Decision:
            {decision}
            """
        )


def stream_response(
    endpoint,
    payload,
    session_key,
):

    try:

        response = requests.post(
            endpoint,
            json=payload,
            stream=True,
            timeout=300,
        )

        response.raise_for_status()

        container = st.container(
            border=True
        )

        output_placeholder = (
            container.empty()
        )

        full_text = ""

        for chunk in response.iter_content(
            chunk_size=1024
        ):

            if chunk:

                text = chunk.decode(
                    "utf-8"
                )

                full_text += text

                st.session_state[
                    session_key
                ] = full_text

                output_placeholder.markdown(
                    f"""
                    <div style="
                        height:650px;
                        overflow-y:auto;
                        padding:1rem;
                        border-radius:10px;
                    ">
                    {full_text}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        return full_text

    except Exception as error:

        st.error(str(error))

        return ""


def export_buttons(
    text_content,
    base_filename,
):

    if not text_content:
        return

    st.divider()

    st.subheader(
        "Export Options"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.download_button(
            label="Download TXT",
            data=generate_txt(
                text_content
            ),
            file_name=(
                f"{base_filename}.txt"
            ),
            mime="text/plain",
            use_container_width=True,
        )

    with col2:

        st.download_button(
            label="Download PDF",
            data=generate_pdf(
                text_content
            ),
            file_name=(
                f"{base_filename}.pdf"
            ),
            mime="application/pdf",
            use_container_width=True,
        )

    with col3:

        st.code(
            text_content,
            language="markdown",
            height=150,
        )

        st.caption(
            "Use top-right copy icon"
        )


# -----------------------------
# SHARED INPUTS
# -----------------------------

st.header(
    "Resume & Job Description"
)

left_col, right_col = st.columns(2)

with left_col:

    st.session_state.resume_text = (
        st.text_area(
            "Paste Resume",
            value=(
                st.session_state.resume_text
            ),
            height=400,
        )
    )

with right_col:

    st.session_state.jd_text = (
        st.text_area(
            "Paste Job Description",
            value=(
                st.session_state.jd_text
            ),
            height=400,
        )
    )

resume = st.session_state.resume_text
jd = st.session_state.jd_text

# -----------------------------
# PAGE 1
# -----------------------------

if page == "Resume Match & Rewrite":

    st.header(
        "Resume Match Analyzer"
    )

    col1, col2 = st.columns(2)

    with col1:

        analyze = st.button(
            "Calculate Match Score",
            use_container_width=True
        )

    with col2:

        rewrite = st.button(
            "Rewrite Resume",
            use_container_width=True
        )

    payload = {
        "resume": resume,
        "job_description": jd,
        "llm_config": llm_config,
    }

    if analyze:

        if validate_inputs(
            resume,
            jd,
            api_key,
        ):

            with st.spinner(
                "Analyzing Resume..."
            ):

                result = stream_response(
                    f"{BACKEND_URL}/resume/match",
                    payload,
                    "analysis_result"
                )

                show_match_banner(
                    result
                )

    if rewrite:

        if validate_inputs(
            resume,
            jd,
            api_key,
        ):

            with st.spinner(
                "Rewriting Resume..."
            ):

                stream_response(
                    f"{BACKEND_URL}/resume/rewrite",
                    payload,
                    "rewrite_result"
                )

    # PERSIST RESULTS
    if st.session_state.analysis_result:

        st.subheader(
            "ATS Analysis Result"
        )

        show_match_banner(
            st.session_state.analysis_result
        )

        export_buttons(
            st.session_state.analysis_result,
            "resume_analysis",
        )

    if st.session_state.rewrite_result:

        st.subheader(
            "Optimized Resume"
        )

        export_buttons(
            st.session_state.rewrite_result,
            "optimized_resume",
        )


# -----------------------------
# PAGE 2
# -----------------------------

elif page == "Interview Preparation":

    st.header(
        "Interview Preparation"
    )

    difficulty = st.selectbox(
        "Difficulty Level",
        [
            "Junior",
            "Mid-Level",
            "Senior",
            "FAANG",
        ]
    )

    generate_questions = st.button(
        "Generate Interview Questions",
        use_container_width=True
    )

    payload = {
        "resume": resume,
        "job_description": jd,
        "difficulty": difficulty,
        "llm_config": llm_config,
    }

    if generate_questions:

        if validate_inputs(
            resume,
            jd,
            api_key,
        ):

            with st.spinner(
                "Generating Questions..."
            ):

                stream_response(
                    f"{BACKEND_URL}/interview/prep",
                    payload,
                    "interview_result"
                )

    # PERSIST RESULTS
    if st.session_state.interview_result:

        st.subheader(
            "Interview Questions"
        )

        export_buttons(
            st.session_state.interview_result,
            "interview_questions",
        )