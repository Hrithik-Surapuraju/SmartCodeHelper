import os
from pathlib import Path
from textwrap import dedent

import streamlit as st

from ai_client import CodeAssistantClient, build_prompt


st.set_page_config(
    page_title="Smart Code Helper",
    page_icon=":material/code_blocks:",
    layout="wide",
)


TASK_OPTIONS = {
    "Explain this code": "Explain the logic step by step, describe important functions, and call out possible edge cases.",
    "Fix this bug": "Find likely bugs, explain the root cause, and provide a corrected version of the code.",
    "Optimize this function": "Improve performance, readability, and maintainability while preserving behavior.",
    "Generate test cases": "Create practical unit tests, including happy paths, edge cases, and failure cases.",
    "Convert code between languages": "Translate the code into the requested target language using idiomatic syntax, preserve behavior, and explain any important language differences.",
    "Refactor this code": "Refactor the code for readability, structure, and maintainability without changing behavior.",
    "Ask a custom question": "",
}

DEMO_FILE = Path("sample_complex_code.py")
RELEASE_LABEL = "June 2025 build"
VERSION_LABEL = "v2025.6"
DEFAULT_MODEL = "gpt-4o"


CUSTOM_CSS = """
<style>
    :root {
        --bg: #f4efe7;
        --paper: #fbf8f3;
        --ink: #172033;
        --muted: #5c6677;
        --line: #d9d0c4;
        --accent: #165d52;
        --accent-soft: #dceee5;
        --warm: #b8612c;
        --warm-soft: rgba(184, 97, 44, 0.08);
        --shadow: 0 20px 50px rgba(23, 32, 51, 0.08);
    }

    .stApp {
        background:
            radial-gradient(circle at top right, rgba(184, 97, 44, 0.12), transparent 28%),
            radial-gradient(circle at top left, rgba(22, 93, 82, 0.12), transparent 34%),
            linear-gradient(180deg, #f6f1ea 0%, var(--bg) 100%);
        color: var(--ink);
    }

    .block-container {
        max-width: 1240px;
        padding-top: 1.75rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3 {
        font-family: Georgia, "Times New Roman", serif;
        letter-spacing: -0.02em;
        color: var(--ink);
    }

    .topbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.75rem;
        color: var(--muted);
        font-size: 0.92rem;
    }

    .topbar-badge {
        display: inline-block;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        background: rgba(23, 32, 51, 0.06);
        color: var(--ink);
        font-weight: 600;
    }

    .hero-shell {
        padding: 1.6rem;
        border: 1px solid rgba(23, 32, 51, 0.08);
        border-radius: 28px;
        background: linear-gradient(135deg, rgba(255,255,255,0.9), rgba(249,243,234,0.96));
        box-shadow: var(--shadow);
        margin-bottom: 1rem;
        position: relative;
        overflow: hidden;
    }

    .hero-shell::after {
        content: "";
        position: absolute;
        width: 280px;
        height: 280px;
        right: -80px;
        top: -100px;
        border-radius: 999px;
        background: radial-gradient(circle, rgba(22,93,82,0.15), rgba(22,93,82,0));
    }

    .hero-meta {
        display: flex;
        gap: 0.5rem;
        flex-wrap: wrap;
        margin-bottom: 0.8rem;
    }

    .hero-kicker, .hero-version {
        display: inline-block;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 600;
    }

    .hero-kicker {
        background: var(--accent-soft);
        color: var(--accent);
    }

    .hero-version {
        background: var(--warm-soft);
        color: var(--warm);
    }

    .hero-copy {
        color: var(--muted);
        font-size: 1rem;
        max-width: 58rem;
        position: relative;
        z-index: 1;
    }

    .feature-strip {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.75rem;
        margin: 1rem 0 1.1rem;
    }

    .feature-card, .stat-card, .note-card {
        border: 1px solid rgba(23, 32, 51, 0.08);
        background: rgba(251, 248, 243, 0.92);
        border-radius: 18px;
        padding: 0.95rem 1rem;
    }

    .feature-card strong,
    .stat-value,
    .note-title {
        color: var(--ink);
    }

    .feature-card span,
    .stat-note,
    .note-copy {
        color: var(--muted);
        display: block;
        margin-top: 0.3rem;
        font-size: 0.92rem;
    }

    .stats-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 0.75rem;
        margin-bottom: 0.8rem;
    }

    .stat-label {
        color: var(--muted);
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }

    .stat-value {
        font-size: 1.45rem;
        font-weight: 700;
        margin-top: 0.35rem;
    }

    .release-note {
        border-left: 4px solid var(--warm);
        padding: 0.95rem 1rem;
        background: rgba(184, 97, 44, 0.07);
        border-radius: 0 16px 16px 0;
        color: var(--ink);
        margin-top: 0.2rem;
        margin-bottom: 1rem;
    }

    .notes-grid {
        display: grid;
        grid-template-columns: 1.1fr 0.9fr;
        gap: 0.8rem;
        margin-bottom: 1rem;
    }

    .changelog-list {
        margin: 0.6rem 0 0;
        padding-left: 1rem;
        color: var(--muted);
    }

    .changelog-list li {
        margin-bottom: 0.45rem;
    }

    .stTextArea textarea, .stTextInput input {
        background: rgba(255, 255, 255, 0.9);
    }

    @media (max-width: 980px) {
        .feature-strip, .stats-grid, .notes-grid {
            grid-template-columns: 1fr;
        }
    }
</style>
"""


def load_demo_code() -> str:
    if DEMO_FILE.exists():
        return DEMO_FILE.read_text(encoding="utf-8")
    return ""


def inject_styles() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_topbar() -> None:
    st.markdown(
        "<div class='topbar'><span>Smart Code Helper release channel</span><span class='topbar-badge'>June 2025</span></div>",
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        dedent(
            f"""
            <section class="hero-shell">
                <div class="hero-meta">
                    <div class="hero-kicker">{RELEASE_LABEL}</div>
                    <div class="hero-version">{VERSION_LABEL}</div>
                </div>
                <h1>Smart Code Helper</h1>
                <p class="hero-copy">
                    Smart Code Helper is a developer workspace for code explanation, debugging,
                    refactoring, test generation, and language conversion. It combines a focused
                    editor workflow, prompt preview, and configurable language conversion in one screen.
                </p>
            </section>
            """
        ),
        unsafe_allow_html=True,
    )


def render_feature_strip() -> None:
    st.markdown(
        """
        <section class="feature-strip">
            <div class="feature-card"><strong>Paste + inspect</strong><span>Drop in complex code and inspect the assembled prompt before execution.</span></div>
            <div class="feature-card"><strong>Debug + refactor</strong><span>Switch from bug hunting to cleanup without leaving the workspace.</span></div>
            <div class="feature-card"><strong>Test generation</strong><span>Use the same code context to request practical unit tests and edge cases.</span></div>
            <div class="feature-card"><strong>Any language -> any language</strong><span>Pick a source and target language directly in the workspace.</span></div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_stats() -> None:
    cards = [
        ("Primary model", DEFAULT_MODEL, "Default release model"),
        ("Framework", "Streamlit 1.46", "Release build"),
        ("SDK", "OpenAI 1.86", "Integrated in this version"),
        ("Converter", "General", "Source and target languages are configurable"),
    ]
    html = ["<section class='stats-grid'>"]
    for label, value, note in cards:
        html.append(
            f"<div class='stat-card'><div class='stat-label'>{label}</div><div class='stat-value'>{value}</div><div class='stat-note'>{note}</div></div>"
        )
    html.append("</section>")
    st.markdown("".join(html), unsafe_allow_html=True)


def render_release_context() -> None:
    st.markdown(
        "<div class='release-note'><strong>Release notes:</strong> Smart Code Helper v2025.6 ships with code explanation, debugging, refactoring, test generation, prompt preview, and source-to-target language conversion.</div>",
        unsafe_allow_html=True,
    )


def render_launch_notes() -> None:
    st.markdown(
        """
        <section class="notes-grid">
            <div class="note-card">
                <div class="note-title">Launch notes</div>
                <div class="note-copy">This release includes visible versioning, stable defaults, prompt transparency, and a demo path for walkthroughs and code reviews.</div>
                <ul class="changelog-list">
                    <li>Release hero and version badge added.</li>
                    <li>Feature summary added to the landing view.</li>
                    <li>Prompt preview kept visible in the main workflow.</li>
                    <li>General source-to-target language conversion added.</li>
                </ul>
            </div>
            <div class="note-card">
                <div class="note-title">Current release</div>
                <div class="note-copy">The workspace focuses on a compact developer flow: paste code, choose a task, review the prompt, and run the assistant.</div>
                <ul class="changelog-list">
                    <li>Default model: <code>gpt-4o</code></li>
                    <li>Release tag: <code>v2025.6</code></li>
                    <li>Custom source and target language conversion</li>
                    <li>Built-in demo sample included</li>
                </ul>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> tuple[str, float]:
    with st.sidebar:
        st.header("Control Panel")
        model = st.text_input("Model", value=DEFAULT_MODEL)
        temperature = st.slider("Creativity", min_value=0.0, max_value=1.0, value=0.2, step=0.1)
        st.caption("Internal release build")
        st.markdown(
            dedent(
                f"""
                **Release channel**

                `{VERSION_LABEL}`

                **Runtime**

                Set your API key before calling the model:

                `OPENAI_API_KEY=your_key_here`

                **Quick demo**

                1. Click **Load June 2025 demo**
                2. Choose **Explain this code** or **Convert code between languages**
                3. Open **Prompt preview**
                4. Click **Run assistant**
                """
            )
        )
    return model, temperature


def ensure_session_defaults() -> None:
    st.session_state.setdefault("code_input", "")
    st.session_state.setdefault("custom_question", "")
    st.session_state.setdefault("language", "Python")
    st.session_state.setdefault("source_language", "Python")
    st.session_state.setdefault("target_language", "JavaScript")


def main() -> None:
    ensure_session_defaults()
    inject_styles()
    render_topbar()
    render_hero()
    render_feature_strip()
    render_stats()
    render_release_context()
    render_launch_notes()
    model, temperature = render_sidebar()

    workspace_tab, workflow_tab, notes_tab = st.tabs(["Workspace", "How It Works", "Release Notes"])

    with workflow_tab:
        st.subheader("Demo flow")
        st.write(
            "Use the built-in sample to test a realistic explanation flow: the code models events, groups them into sessions, and summarizes per-user activity."
        )
        st.write(
            "The prompt preview shows the exact instruction packet assembled from the chosen task, source language, target language when applicable, developer question, and pasted code."
        )
        st.write(
            "The workflow is simple: load demo code, inspect the prompt, run the assistant, and compare the result against the source."
        )

    with notes_tab:
        st.subheader("Release notes")
        st.markdown(
            """
- Added a release-style top bar and version badge.
- Set `gpt-4o` as the default model.
- Added source-to-target language conversion.
- Kept prompt preview visible in the main workflow.
- Included a built-in demo sample for testing.
            """
        )

    with workspace_tab:
        left_col, right_col = st.columns([1.05, 0.95])

        with left_col:
            action_cols = st.columns([1, 1])
            with action_cols[0]:
                if st.button("Load June 2025 demo", use_container_width=True):
                    st.session_state.code_input = load_demo_code()
                    st.session_state.language = "Python"
                    st.session_state.source_language = "Python"
                    st.session_state.target_language = "JavaScript"
                    st.session_state.custom_question = (
                        "Explain this code step by step, mention edge cases, and point out any tradeoffs in the session grouping design."
                    )
            with action_cols[1]:
                if st.button("Clear workspace", use_container_width=True):
                    st.session_state.code_input = ""
                    st.session_state.custom_question = ""

            task = st.selectbox("Choose a task", list(TASK_OPTIONS.keys()), index=0)

            if task == "Convert code between languages":
                conversion_cols = st.columns(2)
                with conversion_cols[0]:
                    source_language = st.text_input("Source language", key="source_language")
                with conversion_cols[1]:
                    target_language = st.text_input("Target language", key="target_language")
                language = source_language
                st.session_state.language = source_language
            else:
                language = st.text_input("Code language", key="language")
                source_language = language
                target_language = ""

            code = st.text_area(
                "Paste code",
                key="code_input",
                height=430,
                placeholder="Paste your code here...",
            )
            custom_question = st.text_area(
                "Question or request",
                key="custom_question",
                height=130,
                placeholder="Example: Explain why this function fails on empty input.",
            )

            submitted = st.button("Run assistant", type="primary", use_container_width=True)

        with right_col:
            st.subheader("Assistant output")
            response_box = st.empty()

            task_instruction = TASK_OPTIONS[task]
            prompt = build_prompt(
                task=task,
                task_instruction=task_instruction,
                code=code,
                language=language,
                custom_question=custom_question,
                source_language=source_language,
                target_language=target_language,
            )

            with st.expander("Prompt preview", expanded=True):
                st.code(prompt, language="markdown")

            if not submitted:
                response_box.info(
                    "Load the demo or paste your own code, then click **Run assistant** to continue."
                )
                return

            if not code.strip():
                response_box.error("Paste some code first so the assistant has something to work with.")
                return

            if task == "Convert code between languages" and (not source_language.strip() or not target_language.strip()):
                response_box.error("Enter both a source language and a target language for conversion.")
                return

            if not os.getenv("OPENAI_API_KEY"):
                response_box.warning(
                    "The app is ready, but it needs `OPENAI_API_KEY` before it can contact the model. You can still inspect the prompt preview right now."
                )
                return

            client = CodeAssistantClient(model=model, temperature=temperature)

            with st.spinner("Analyzing code..."):
                try:
                    answer = client.run(prompt)
                except Exception as exc:
                    response_box.error(f"Request failed: {exc}")
                    return

            response_box.markdown(answer)


if __name__ == "__main__":
    main()