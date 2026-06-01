"""
ATS Resume Pipeline — Streamlit App
Automates the 6-step ATS resume pipeline using the Anthropic API + local pdflatex.
"""

import os
import re
import subprocess
from pathlib import Path

import anthropic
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
    path = BASE_FILES[lang] / filename
    if path.exists():
        return path.read_text(encoding="utf-8")
    # Try case-insensitive fallback
    for f in BASE_FILES[lang].glob("*"):
        if f.name.lower() == filename.lower():
            return f.read_text(encoding="utf-8")
    return f"[FILE NOT FOUND: {path}]"


def detect_language(jd_text: str, client: anthropic.Anthropic) -> str:
    resp = client.messages.create(
        model=MODEL,
        max_tokens=5,
        messages=[{
            "role": "user",
            "content": (
                "Is the following text primarily in German or English? "
                "Reply with exactly one word: German or English.\n\n"
                + jd_text[:800]
            ),
        }],
    )
    word = resp.content[0].text.strip().lower()
    return "German" if "german" in word else "English"


def stream_claude(client: anthropic.Anthropic, prompt: str, placeholder) -> str:
    """Stream a Claude response into a Streamlit placeholder. Returns full text."""
    full = ""
    with client.messages.stream(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        for chunk in stream.text_stream:
            full += chunk
            placeholder.markdown(full + "▌")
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

    api_key = st.text_input(
        "Anthropic API Key",
        type="password",
        value=os.environ.get("ANTHROPIC_API_KEY", ""),
        help="Get yours at console.anthropic.com",
    )

    st.divider()
    st.subheader("📁 Base Files")

    for lang in ("English", "German"):
        for fname in ("resume.md", "project_info.md"):
            p = BASE_FILES[lang] / fname
            label = f"{lang[:2]} · {fname}"
            if p.exists():
                st.success(f"✓ {label}", icon="✅")
            else:
                st.error(f"✗ {label}", icon="❌")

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

col_jd, col_opts = st.columns([3, 1])

with col_jd:
    jd_text = st.text_area(
        "Job Description",
        height=320,
        placeholder="Paste the full job description here…",
        help="Copy the complete JD from the job posting.",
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

if run_btn:
    client = anthropic.Anthropic(api_key=api_key)

    # ── Language detection ──────────────────────────────────────────────────
    with st.spinner("Detecting language…"):
        lang = lang_override if lang_override != "Auto-detect" else detect_language(jd_text, client)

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
        instructions = read_skill_file("01_ats_analysis.md")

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

        raw = stream_claude(client, prompt, out)

        # Extract folder name
        m = re.search(r"COMPANY_FOLDER:\s*(.+)", raw)
        folder_name   = m.group(1).strip() if m else "Company — Role"
        ats_report    = raw.replace(f"COMPANY_FOLDER: {folder_name}", "").strip()

        state["ats_report"]     = ats_report
        state["company_folder"] = folder_name

        company_dir = OUTPUT_BASE / folder_name
        save(company_dir / "ATS_Report.md", ats_report)

        st.success(f"✅ ATS_Report.md → `{company_dir.name}`")

    progress.progress(1 / 6, text="Step 1 complete")

    # ════════════════════════════════════════════════════════════════════════
    # STEP 2 — Resume Rewrite
    # ════════════════════════════════════════════════════════════════════════
    with st.expander("**Step 2 — Resume Rewrite & LaTeX Mapping**", expanded=True):
        out = st.empty()
        instructions = read_skill_file("02_resume_rewrite.md")

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### BASE RESUME (resume.md):
{resume_base}

### PROJECT PORTFOLIO (project_info.md):
{project_info}

### STEP 1 ATS REPORT (ATS_Report.md):
{state['ats_report']}

---
Output your response in this exact format:

=== RESUME.MD START ===
[Full Markdown resume here]
=== RESUME.MD END ===

=== RESUME.TEX START ===
[Full LaTeX resume here — no markdown fences, raw .tex content only]
=== RESUME.TEX END ===
"""

        raw = stream_claude(client, prompt, out)

        resume_md  = extract_between(raw, "=== RESUME.MD START ===",  "=== RESUME.MD END ===")
        resume_tex = extract_between(raw, "=== RESUME.TEX START ===", "=== RESUME.TEX END ===")

        # Fallback: try code blocks
        if not resume_md:
            resume_md = extract_code_block(raw, "markdown") or extract_code_block(raw, "md")
        if not resume_tex:
            resume_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        state["resume_tex"] = resume_tex or ""

        company_dir = OUTPUT_BASE / state["company_folder"]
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
        instructions = read_skill_file("03_cover_letter.md")

        prompt = f"""{instructions}

---
## ATTACHMENTS FOR PROCESSING

### JOB DESCRIPTION:
{jd_text}

### PROJECT PORTFOLIO (project_info.md):
{project_info}

### STEP 1 ATS REPORT (ATS_Report.md):
{state['ats_report']}

---
Output your response in this exact format:

=== CL.MD START ===
[Full Markdown cover letter here]
=== CL.MD END ===

=== CL.TEX START ===
[Full LaTeX cover letter here — raw .tex content only, no markdown fences]
=== CL.TEX END ===
"""

        raw = stream_claude(client, prompt, out)

        cl_md  = extract_between(raw, "=== CL.MD START ===",  "=== CL.MD END ===")
        cl_tex = extract_between(raw, "=== CL.TEX START ===", "=== CL.TEX END ===")

        if not cl_md:
            cl_md = extract_code_block(raw, "markdown")
        if not cl_tex:
            cl_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        state["cover_letter_tex"] = cl_tex or ""

        company_dir = OUTPUT_BASE / state["company_folder"]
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
        company_dir = OUTPUT_BASE / state["company_folder"]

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
        instructions = read_skill_file("05_job_description_archival.md")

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

        raw = stream_claude(client, prompt, out)

        jd_md  = extract_between(raw, "=== JD.MD START ===",  "=== JD.MD END ===")
        jd_tex = extract_between(raw, "=== JD.TEX START ===", "=== JD.TEX END ===")

        if not jd_md:
            jd_md = extract_code_block(raw, "markdown")
        if not jd_tex:
            jd_tex = extract_code_block(raw, "latex") or extract_code_block(raw, "tex")

        company_dir = OUTPUT_BASE / state["company_folder"]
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
        instructions = read_skill_file("06_visual_layout_and_eye_test.md")

        company_dir = OUTPUT_BASE / state["company_folder"]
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

        raw = stream_claude(client, prompt, out)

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

    company_dir = OUTPUT_BASE / state["company_folder"]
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
