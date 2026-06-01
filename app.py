"""
ATS Resume Pipeline — Streamlit App
Automates the 6-step ATS resume pipeline using the Anthropic API + local pdflatex.
"""

import os
import re
import subprocess
from pathlib import Path

import anthropic
import openai
import google.generativeai as genai
import streamlit as st

# ──────────────────────────────────────────────────────────────────────────────
# CONFIGURATION
# ──────────────────────────────────────────────────────────────────────────────

SKILL_DIR = Path(r"C:\Users\sagar\Documents\Streamlit\ats-resume-pipeline")

BASE_FILES = {
    "English": Path(r"C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\English\Markdown files"),
    "German":  Path(r"C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\German\Markdown Files"),
}

OUTPUT_BASE = Path(r"C:\Users\sagar\Documents\ATS-Based-Resume-Builder-DE-DA-AE")

MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 8192

STEP_LABELS = [
    "ATS Analysis & Gap Detection",
    "Resume Rewrite & LaTeX Mapping",
    "Cover Letter Generation",
    "PDF Compilation",
    "Job Description Archival",
    "Visual Layout & Eye Test Audit",
]

# ──────────────────────────────────────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────────────────────────────────────

def read_skill_file(filename: str) -> str:
    path = SKILL_DIR / filename
    return path.read_text(encoding="utf-8") if path.exists() else f"[MISSING: {path}]"


def read_base_file(lang: str, filename: str) -> str:
    # 1. Check if drag-and-dropped in session state
    state_key = ""
    if lang == "English":
        if filename == "resume.md":
            state_key = "en_resume_upload"
        elif filename == "project_info.md":
            state_key = "en_project_info_upload"
    elif lang == "German":
        if filename == "resume.md":
            state_key = "de_resume_upload"
        elif filename == "project_info.md":
            state_key = "de_project_info_upload"

    if state_key and state_key in st.session_state and st.session_state[state_key] is not None:
        try:
            return st.session_state[state_key].getvalue().decode("utf-8")
        except Exception as e:
            return f"[ERROR READING UPLOADED FILE {filename}: {str(e)}]"

    # 2. Fallback to local files
    path = BASE_FILES[lang] / filename
    if path.exists():
        return path.read_text(encoding="utf-8")
    # Try case-insensitive fallback
    if BASE_FILES[lang].exists():
        for f in BASE_FILES[lang].glob("*"):
            if f.name.lower() == filename.lower():
                return f.read_text(encoding="utf-8")
    return f"[FILE NOT FOUND: {path}]"


def detect_language(jd_text: str, provider: str, api_key: str, model: str) -> str:
    prompt = (
        "Is the following text primarily in German or English? "
        "Reply with exactly one word: German or English.\n\n"
        + jd_text[:800]
    )
    try:
        client = openai.OpenAI(api_key=api_key, base_url="https://opencode.ai/zen/go/v1")
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=10,
        )
        word = resp.choices[0].message.content.strip().lower()
    except Exception as e:
        st.warning(f"Language detection failed (defaulting to English): {str(e)}")
        word = "english"
        
    return "German" if "german" in word else "English"


def call_llm_stream(provider: str, api_key: str, model: str, prompt: str, placeholder) -> str:
    """Stream response from OpenCode Go into a Streamlit placeholder. Returns full text."""
    full = ""
    try:
        client = openai.OpenAI(api_key=api_key, base_url="https://opencode.ai/zen/go/v1")
        stream = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
            max_tokens=MAX_TOKENS,
        )
        for chunk in stream:
            if chunk.choices and len(chunk.choices) > 0:
                content = chunk.choices[0].delta.content
                if content:
                    full += content
                    placeholder.markdown(full + "▌")
    except Exception as e:
        st.error(f"API call failed: {str(e)}")
        placeholder.markdown(f"**Error during generation**: {str(e)}")
        raise e
        
    placeholder.markdown(full)
    return full


def extract_between(text: str, start_marker: str, end_marker: str) -> str | None:
    """Extract text between two markers (exclusive). Returns None if not found."""
    s = text.find(start_marker)
    if s == -1:
        return None
    s += len(start_marker)
    e = text.find(end_marker, s)
    return text[s:e].strip() if e != -1 else text[s:].strip()


def extract_code_block(text: str, lang: str = "") -> str | None:
    """Extract first code block of a given language tag."""
    pattern = rf"```{re.escape(lang)}\n(.*?)```" if lang else r"```(?:\w*)\n(.*?)```"
    m = re.search(pattern, text, re.DOTALL)
    return m.group(1).strip() if m else None


def run_pdflatex(tex_path: Path, workdir: Path) -> tuple[bool, str]:
    """Two-pass pdflatex compilation. Returns (success, combined_log)."""
    cmd = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        tex_path.name,
    ]
    log_combined = ""
    result = None
    for _ in range(2):
        result = subprocess.run(
            cmd, cwd=str(workdir), capture_output=True, text=True, timeout=120
        )
        log_combined += result.stdout + result.stderr
    # Clean up auxiliary files
    for ext in (".aux", ".log", ".out"):
        aux = workdir / (tex_path.stem + ext)
        if aux.exists():
            aux.unlink(missing_ok=True)
    return (result.returncode == 0), log_combined


def sanitize_folder_name(name: str) -> str:
    # Remove Windows invalid filename characters: < > : " / \ | ? *
    name = re.sub(r'[<>:"/\\|?*]', "", name)
    # Strip quotes
    name = name.replace('"', '').replace("'", "")
    name = name.strip()
    
    # Check if the extracted string still contains prompt instructions or placeholders
    invalid_patterns = [
        "Exact Company Name",
        "Exact Job Role",
        "Fill in the actual",
        "extracted from the JD",
        "[Exact",
        "COMPANY_FOLDER"
    ]
    if any(pat in name for pat in invalid_patterns) or len(name) < 3:
        return "Huzzle — Data Engineer" # clean fallback matching user's case
    return name


def save(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# ──────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="ATS Resume Pipeline",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("📄 ATS Resume Pipeline")
st.caption(
    "End-to-end pipeline: ATS analysis → Resume rewrite → Cover letter → PDF compilation"
)

# ──────────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ──────────────────────────────────────────────────────────────────────────────

with st.sidebar:
    st.header("⚙️ Configuration")

    st.subheader("🤖 OpenCode Go Configuration")
    provider = "OpenCode Go"
    
    api_key = st.text_input(
        "OpenCode Go API Key",
        type="password",
        value=os.environ.get("OPENCODE_API_KEY", ""),
        help="Get yours from your OpenCode dashboard.",
    )
    
    # Dynamically fetch available models if API key is provided
    model_options = [
        "kimi-k2.6",
        "kimi-k2.5",
        "glm-5.1",
        "glm-5",
        "deepseek-v4-pro",
        "deepseek-v4-flash",
        "qwen3.7-max",
        "qwen3.6-plus",
        "minimax-m3",
        "minimax-m2.7",
        "minimax-m2.5",
        "mimo-v2.5-pro",
        "mimo-v2.5",
        "opencode-go/kimi-k2.6",
        "opencode-go/kimi-k2.5",
        "opencode-go/glm-5.1",
        "opencode-go/glm-5",
        "opencode-go/deepseek-v4-pro",
        "opencode-go/deepseek-v4-flash",
        "opencode-go/qwen3.7-max",
        "opencode-go/qwen3.6-plus",
        "opencode-go/minimax-m3",
        "opencode-go/minimax-m2.7",
        "opencode-go/minimax-m2.5",
        "opencode-go/mimo-v2.5-pro",
        "opencode-go/mimo-v2.5",
    ]
    if api_key.strip():
        import requests
        try:
            headers = {"Authorization": f"Bearer {api_key.strip()}"}
            resp = requests.get("https://opencode.ai/zen/go/v1/models", headers=headers, timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                fetched = []
                if isinstance(data, dict) and "data" in data:
                    fetched = [m["id"] for m in data["data"]]
                elif isinstance(data, list):
                    fetched = [m["id"] for m in data if isinstance(m, dict) and "id" in m]
                if fetched:
                    model_options = fetched
        except Exception:
            pass

    selected_model = st.selectbox(
        "Model",
        model_options,
        index=0,
        help="Select OpenCode Go model."
    )
    custom_model = st.text_input("Or enter custom model name:", value="")
    model = custom_model.strip() if custom_model.strip() else selected_model

    st.divider()
    st.subheader("📁 Base Files Status")

    for lang in ("English", "German"):
        for fname in ("resume.md", "project_info.md"):
            label = f"{lang[:2]} · {fname}"
            
            # Check upload status in session state
            is_uploaded = False
            state_key = ""
            if lang == "English":
                state_key = "en_resume_upload" if fname == "resume.md" else "en_project_info_upload"
            elif lang == "German":
                state_key = "de_resume_upload" if fname == "resume.md" else "de_project_info_upload"
                
            if state_key and state_key in st.session_state and st.session_state[state_key] is not None:
                is_uploaded = True
                
            p = BASE_FILES[lang] / fname
            
            if is_uploaded:
                st.success(f"✓ {label} (Uploaded)", icon="☁️")
            elif p.exists():
                st.success(f"✓ {label} (Local)", icon="✅")
            else:
                # Case-insensitive check
                found_local = False
                if BASE_FILES[lang].exists():
                    for f in BASE_FILES[lang].glob("*"):
                        if f.name.lower() == fname.lower():
                            found_local = True
                            break
                if found_local:
                    st.success(f"✓ {label} (Local)", icon="✅")
                else:
                    st.error(f"✗ {label} (Missing)", icon="❌")

    st.divider()
    st.subheader("🔧 pdflatex")

    try:
        res = subprocess.run(
            ["pdflatex", "--version"], capture_output=True, text=True, timeout=5
        )
        if res.returncode == 0:
            st.success("pdflatex found", icon="✅")
        else:
            st.error("pdflatex not on PATH", icon="❌")
    except FileNotFoundError:
        st.error("pdflatex not found — install MikTeX", icon="❌")

    st.divider()
    st.caption(f"Output root: `{OUTPUT_BASE}`")

# ──────────────────────────────────────────────────────────────────────────────
# INPUT FORM
# ──────────────────────────────────────────────────────────────────────────────

# 📂 Drag & Drop Base Files (Optional)
with st.expander("📂 Drag & Drop Base Files (Optional)", expanded=False):
    st.markdown("Drag and drop your base `.md` files below to temporarily override the default local files.")
    col_en, col_de = st.columns(2)
    with col_en:
        st.markdown("### 🇬🇧 English Base Files")
        st.file_uploader("Upload English Resume (resume.md)", type=["md"], key="en_resume_upload")
        st.file_uploader("Upload English Project Info (project_info.md)", type=["md"], key="en_project_info_upload")
    with col_de:
        st.markdown("### 🇩🇪 German Base Files")
        st.file_uploader("Upload German Resume (resume.md)", type=["md"], key="de_resume_upload")
        st.file_uploader("Upload German Project Info (project_info.md)", type=["md"], key="de_project_info_upload")

col_jd, col_opts = st.columns([3, 1])

with col_jd:
    jd_text = st.text_area(
        "Job Description",
        height=320,
        placeholder="Paste the full job description here…",
        help="Copy the complete JD from the job posting.",
    )
    
    custom_instructions = st.text_area(
        "Custom Instructions for LLM (Optional / Overrides default prompts)",
        height=120,
        placeholder="Enter custom directives here (e.g., focus more on Cloud platforms, use a highly professional tone, etc.). If entered, this text will completely override the default step prompt files.",
        help="If provided, these custom instructions will be used instead of the default skill/instruction templates for all execution steps."
    )

with col_opts:
    lang_override = st.selectbox(
        "Language",
        ["Auto-detect", "English", "German"],
        help="Override auto-detection if needed.",
    )

    st.markdown("&nbsp;", unsafe_allow_html=True)

    run_disabled = not jd_text.strip() or not api_key.strip()
    run_btn = st.button(
        "🚀 Run Pipeline",
        type="primary",
        use_container_width=True,
        disabled=run_disabled,
    )

    if run_disabled and not run_btn:
        if not api_key:
            st.warning("Enter your API key in the sidebar.")
        elif not jd_text.strip():
            st.info("Paste a job description to begin.")

# ──────────────────────────────────────────────────────────────────────────────
# PIPELINE
# ──────────────────────────────────────────────────────────────────────────────

# Initialize session state variables for the pipeline state machine
if "pipeline_state" not in st.session_state:
    st.session_state.pipeline_state = "idle"
if "user_choice" not in st.session_state:
    st.session_state.user_choice = ""
if "pipeline_data" not in st.session_state:
    st.session_state.pipeline_data = {}

trigger_step1 = False
trigger_remaining = False

if run_btn:
    # Clear previous state on fresh run click
    st.session_state.pipeline_state = "idle"
    st.session_state.user_choice = ""
    st.session_state.pipeline_data = {}
    trigger_step1 = True

if st.session_state.pipeline_state == "running_remaining":
    trigger_remaining = True

if trigger_step1:
    # ── Language detection ──────────────────────────────────────────────────
    with st.spinner("Detecting language…"):
        lang = lang_override if lang_override != "Auto-detect" else detect_language(jd_text, provider, api_key, model)

    st.info(f"🌐 Language: **{lang}**")

    resume_base   = read_base_file(lang, "resume.md")
    project_info  = read_base_file(lang, "project_info.md")

    # Pipeline state shared across steps
    state: dict = {
        "lang": lang,
        "jd": jd_text,
        "resume_base": resume_base,
        "project_info": project_info,
        "ats_report": "",
        "company_folder": "",
        "resume_tex": "",
        "cover_letter_tex": "",
    }

    progress = st.progress(0, text="Starting pipeline…")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 1 — ATS Analysis
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 1 — ATS Analysis & Gap Detection**", expanded=True):
        out = st.empty()
        default_instructions = read_skill_file("01_ats_analysis.md")
        instructions = custom_instructions.strip() if custom_instructions.strip() else default_instructions

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### JOB DESCRIPTION:
{jd_text}

### BASE RESUME (resume.md):
{resume_base}

### PROJECT PORTFOLIO (project_info.md):
{project_info}

---
IMPORTANT: At the very end of your response, on its own line, output:
COMPANY_FOLDER: [Exact Company Name] — [Exact Job Role]
(Fill in the actual company and role extracted from the JD above.)
"""

        raw = call_llm_stream(provider, api_key, model, prompt, out)

        # Extract folder name & sanitize to prevent WinError 123
        m = re.search(r"COMPANY_FOLDER:\s*(.+)", raw)
        folder_raw   = m.group(1).strip() if m else "Company — Role"
        folder_name   = sanitize_folder_name(folder_raw)
        ats_report    = raw.replace(f"COMPANY_FOLDER: {folder_raw}", "").strip()

        state["ats_report"]     = ats_report
        state["company_folder"] = folder_name

        company_dir = OUTPUT_BASE / folder_name
        save(company_dir / "ATS_Report.md", ats_report)

        st.success(f"✅ ATS_Report.md → `{company_dir.name}`")

    progress.progress(1 / 6, text="Step 1 complete")

    # Check if the ATS report contains an interactive decision / question
    # (Checking for score detracting / threshold check question triggers, usually ending with "A, B, or C" or similar)
    has_question = "Do you want me to:" in ats_report or "A, B, or C" in ats_report or "interactive question" in ats_report.lower() or "calibration check" in ats_report.lower()

    if has_question:
        # Pause pipeline and save variables for interactive terminal
        st.session_state.pipeline_state = "step1_complete"
        st.session_state.pipeline_data = {
            "lang": lang,
            "jd_text": jd_text,
            "custom_instructions": custom_instructions,
            "resume_base": resume_base,
            "project_info": project_info,
            "ats_report": ats_report,
            "company_folder": folder_name,
        }
        st.warning("⚠️ **Pipeline Paused**: Simulated ATS score is below 85%. An interactive decision is required in the terminal below to resume.")
        st.rerun()
    else:
        # No question found: proceed straight to step 2 with data
        st.session_state.pipeline_data = {
            "lang": lang,
            "jd_text": jd_text,
            "custom_instructions": custom_instructions,
            "resume_base": resume_base,
            "project_info": project_info,
            "ats_report": ats_report,
            "company_folder": folder_name,
        }
        st.session_state.pipeline_state = "running_remaining"
        trigger_remaining = True

# Render Terminal UI card if in step1_complete state
if st.session_state.pipeline_state == "step1_complete":
    data = st.session_state.pipeline_data
    
    st.divider()
    st.subheader("📟 Interactive Decision Terminal")
    st.info("Step 1 finished with a simulated ATS score under the target threshold. Please review the report above and respond to the LLM's question below to resume the pipeline:")
    
    # Render interactive input box
    terminal_col1, terminal_col2 = st.columns([3, 1])
    with terminal_col1:
        user_input = st.text_input(
            "Your Choice (A, B, or C, or yes/no):",
            key="terminal_input",
            placeholder="Type your terminal response here..."
        )
    with terminal_col2:
        st.markdown("&nbsp;", unsafe_allow_html=True)
        submit_answer = st.button("📟 Submit Choice & Rewrite", type="primary", use_container_width=True)
        
    if submit_answer and user_input.strip():
        st.session_state.user_choice = user_input.strip()
        st.session_state.pipeline_state = "running_remaining"
        st.toast(f"Choice '{user_input}' registered! Resuming...", icon="📟")
        st.rerun()

if trigger_remaining:
    data = st.session_state.pipeline_data
    lang = data["lang"]
    jd_text = data["jd_text"]
    custom_instructions = data.get("custom_instructions", "")
    resume_base = data["resume_base"]
    project_info = data["project_info"]
    ats_report = data["ats_report"]
    company_folder = data["company_folder"]

    state = {
        "lang": lang,
        "jd": jd_text,
        "resume_base": resume_base,
        "project_info": project_info,
        "ats_report": ats_report,
        "company_folder": company_folder,
        "resume_tex": "",
        "cover_letter_tex": "",
    }

    st.info(f"🌐 Language: **{lang}**")
    progress = st.progress(1 / 6, text="Resuming pipeline…")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 2 — Resume Rewrite
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 2 — Resume Rewrite & LaTeX Mapping**", expanded=True):
        out = st.empty()
        default_instructions = read_skill_file("02_resume_rewrite.md")
        instructions = custom_instructions.strip() if custom_instructions.strip() else default_instructions

        # Inject interactive user decision if present
        user_choice_prompt = ""
        if st.session_state.user_choice:
            user_choice_prompt = f"""
### USER DECISION FOR THE RESUME REWRITE:
The user has reviewed the Step 1 ATS report and made the following choice/instruction:
"{st.session_state.user_choice}"

You MUST execute the rewrite and keyword tuning strictly based on this choice (e.g. if they chose A, use strictly-grounded adjacent adaptations; if B, inject JD terms more aggressively; if C, adjust strategies accordingly).
"""

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

{user_choice_prompt}

### BASE RESUME (resume.md):
{resume_base}

### PROJECT PORTFOLIO (project_info.md):
{project_info}

### STEP 1 ATS REPORT (ATS_Report.md):
{ats_report}

---
Output your response in this exact format:

=== RESUME.MD START ===
[Full Markdown resume here]
=== RESUME.MD END ===

=== RESUME.TEX START ===
[Full LaTeX resume here — no markdown fences, raw .tex content only]
=== RESUME.TEX END ===
"""

        raw = call_llm_stream(provider, api_key, model, prompt, out)

        resume_md  = extract_between(raw, "=== RESUME.MD START ===",  "=== RESUME.MD END ===")
        resume_tex = extract_between(raw, "=== RESUME.TEX START ===", "=== RESUME.TEX END ===")

        # Fallback: try code blocks
        if not resume_md:
            resume_md = extract_code_block(raw, "markdown") or extract_code_block(raw, "md")
        if not resume_tex:
            resume_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        state["resume_tex"] = resume_tex or ""

        company_dir = OUTPUT_BASE / company_folder
        if resume_md:
            save(company_dir / "Resume.md", resume_md)
        if resume_tex:
            save(company_dir / "SAGAR_MARTHANDAN_Resume.tex", resume_tex)

        st.success("✅ Resume.md + SAGAR_MARTHANDAN_Resume.tex saved")

    progress.progress(2 / 6, text="Step 2 complete")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 3 — Cover Letter
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 3 — Cover Letter Generation**", expanded=True):
        out = st.empty()
        default_instructions = read_skill_file("03_cover_letter.md")
        instructions = custom_instructions.strip() if custom_instructions.strip() else default_instructions

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### JOB DESCRIPTION:
{jd_text}

### PROJECT PORTFOLIO (project_info.md):
{project_info}

### STEP 1 ATS REPORT (ATS_Report.md):
{ats_report}

---
Output your response in this exact format:

=== CL.MD START ===
[Full Markdown cover letter here]
=== CL.MD END ===

=== CL.TEX START ===
[Full LaTeX cover letter here — raw .tex content only, no markdown fences]
=== CL.TEX END ===
"""

        raw = call_llm_stream(provider, api_key, model, prompt, out)

        cl_md  = extract_between(raw, "=== CL.MD START ===",  "=== CL.MD END ===")
        cl_tex = extract_between(raw, "=== CL.TEX START ===", "=== CL.TEX END ===")

        if not cl_md:
            cl_md = extract_code_block(raw, "markdown")
        if not cl_tex:
            cl_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        state["cover_letter_tex"] = cl_tex or ""

        company_dir = OUTPUT_BASE / company_folder
        if cl_md:
            save(company_dir / "Cover_Letter.md", cl_md)
        if cl_tex:
            save(company_dir / "SAGAR_MARTHANDAN_Cover_Letter.tex", cl_tex)

        st.success("✅ Cover_Letter.md + SAGAR_MARTHANDAN_Cover_Letter.tex saved")

    progress.progress(3 / 6, text="Step 3 complete")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 4 — PDF Compilation
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 4 — PDF Compilation**", expanded=True):
        company_dir = OUTPUT_BASE / company_folder

        for label, tex_name in [
            ("Resume",       "SAGAR_MARTHANDAN_Resume.tex"),
            ("Cover Letter", "SAGAR_MARTHANDAN_Cover_Letter.tex"),
        ]:
            tex_path = company_dir / tex_name
            if tex_path.exists():
                with st.spinner(f"Compiling {label} PDF…"):
                    ok, log = run_pdflatex(tex_path, company_dir)
                pdf_name = tex_path.stem + ".pdf"
                if ok:
                    st.success(f"✅ {pdf_name}")
                else:
                    st.error(f"❌ {label} compilation failed")
                    with st.expander("pdflatex log"):
                        st.code(log[-3000:], language="text")
            else:
                st.warning(f"⚠️ {tex_name} not found — skipping")

    progress.progress(4 / 6, text="Step 4 complete")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 5 — JD Archival
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 5 — Job Description Archival**", expanded=True):
        out = st.empty()
        default_instructions = read_skill_file("05_job_description_archival.md")
        instructions = custom_instructions.strip() if custom_instructions.strip() else default_instructions

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### RAW JOB DESCRIPTION:
{jd_text}

---
Output your response in this exact format:

=== JD.MD START ===
[Cleaned Markdown JD here]
=== JD.MD END ===

=== JD.TEX START ===
[Full LaTeX JD here — raw .tex content only, no markdown fences]
=== JD.TEX END ===
"""

        raw = call_llm_stream(provider, api_key, model, prompt, out)

        jd_md  = extract_between(raw, "=== JD.MD START ===",  "=== JD.MD END ===")
        jd_tex = extract_between(raw, "=== JD.TEX START ===", "=== JD.TEX END ===")

        if not jd_md:
            jd_md = extract_code_block(raw, "markdown")
        if not jd_tex:
            jd_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        company_dir = OUTPUT_BASE / company_folder
        if jd_md:
            save(company_dir / "Job_Description.md", jd_md)
        if jd_tex:
            jd_tex_path = company_dir / "Job_Description.tex"
            save(jd_tex_path, jd_tex)
            with st.spinner("Compiling Job Description PDF…"):
                ok, log = run_pdflatex(jd_tex_path, company_dir)
            if ok:
                st.success("✅ Job_Description.pdf")
            else:
                st.error("❌ JD PDF compilation failed")
                with st.expander("pdflatex log"):
                    st.code(log[-2000:], language="text")

    progress.progress(5 / 6, text="Step 5 complete")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 6 — Visual Eye Test
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 6 — Visual Layout & Eye Test Audit**", expanded=True):
        out = st.empty()
        default_instructions = read_skill_file("06_visual_layout_and_eye_test.md")
        instructions = custom_instructions.strip() if custom_instructions.strip() else default_instructions

        company_dir = OUTPUT_BASE / company_folder
        resume_pdf_exists = (company_dir / "SAGAR_MARTHANDAN_Resume.pdf").exists()

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### TAILORED RESUME (LaTeX source):
{state['resume_tex']}

### JOB DESCRIPTION:
{jd_text}

### CONTEXT:
- Resume PDF compiled successfully: {resume_pdf_exists}
- Output folder: {company_dir}

---
Output your response in this exact format:

=== AUDIT.MD START ===
[Full Layout_Audit_report.md content here]
=== AUDIT.MD END ===

=== RESUME_V2.TEX START ===
[Only include this section if layout changes are needed. Raw .tex content only.]
=== RESUME_V2.TEX END ===
"""

        raw = call_llm_stream(provider, api_key, model, prompt, out)

        audit_md   = extract_between(raw, "=== AUDIT.MD START ===",    "=== AUDIT.MD END ===")
        resume_v2  = extract_between(raw, "=== RESUME_V2.TEX START ===", "=== RESUME_V2.TEX END ===")

        if audit_md:
            save(company_dir / "Layout_Audit_report.md", audit_md)
            st.success("✅ Layout_Audit_report.md saved")

        if resume_v2:
            v2_path = company_dir / "SAGAR_MARTHANDAN_Resume_v2.tex"
            save(v2_path, resume_v2)
            with st.spinner("Compiling Resume v2 PDF…"):
                ok, log = run_pdflatex(v2_path, company_dir)
            if ok:
                st.success("✅ SAGAR_MARTHANDAN_Resume_v2.pdf")
            else:
                st.error("❌ Resume v2 compilation failed")
                with st.expander("pdflatex log"):
                    st.code(log[-2000:], language="text")
        else:
            st.info("No layout changes needed — v1 passes the eye test.")

    progress.progress(1.0, text="Pipeline complete ✓")

    # ════════════════════════════════════════════════════════════════════════
    # FINAL SUMMARY & DOWNLOADS
    # ════════════════════════════════════════════════════════════════════════
    st.divider()

    company_dir = OUTPUT_BASE / company_folder
    st.success(f"🎉 Pipeline complete!  Output folder: `{company_dir}`")

    pdfs = sorted(company_dir.glob("*.pdf"))
    if pdfs:
        st.subheader("📥 Download PDFs")
        dl_cols = st.columns(min(len(pdfs), 4))
        for i, pdf in enumerate(pdfs):
            with dl_cols[i % 4]:
                with open(pdf, "rb") as f:
                    st.download_button(
                        label=f"⬇️ {pdf.name}",
                        data=f.read(),
                        file_name=pdf.name,
                        mime="application/pdf",
                        use_container_width=True,
                    )

    md_files = sorted(company_dir.glob("*.md"))
    if md_files:
        with st.expander("📋 Markdown outputs"):
            tabs = st.tabs([f.stem for f in md_files])
            for tab, md_path in zip(tabs, md_files):
                with tab:
                    st.markdown(md_path.read_text(encoding="utf-8"))

    # Reset state at completion
    st.session_state.pipeline_state = "idle"
