# Pipeline Step 5: Job Description Clean, Format, and Archival Pipeline

## Objective
Clean, properly format, and structure the raw pasted target Job Description (JD) into a beautiful markdown document and a bulletproof LaTeX file, ready for local PDF compilation to serve as a permanent, pristine reference asset for interview preparation.

## Inputs
- **Target Job Description (JD):** [PASTE TARGET JOB DESCRIPTION AT THE BOTTOM]

## Execution Rules & Formatting Standards

To guarantee you have a professional reference copy for future interview preparation, standardize the raw, messy pasted JD using the following architectural formatting rules:

### 1. Markdown Standardization (`Job_Description.md`)
* Strip out random web tracking metadata, tracking tokens, cookies, application system buttons, application deadlines, and duplicate text fields.
* Re-structure the raw text using clean, consistent Markdown typography:
  * `# [Company Name] — [Job Position Title]` (Main Header)
  * `## Core Role Overview & Context`
  * `## Target Profile Requirements (What You Bring)`
  * `## Primary Responsibilities & Daily Operations`
  * `## Tech Stack & Tooling Requirements`

### 2. LaTeX Mapping Configuration (`Job_Description.tex`)
Generate a fully styled, highly readable standalone LaTeX source code block for the archived JD. To prevent compilation crashes caused by unescaped characters in raw job board text, apply these safety configurations strictly:
* Force a clean, modern sans-serif corporate layout using standard packages:
```latex
  \documentclass[11pt,a4paper]{article}
  \usepackage[margin=0.8in]{geometry}
  \usepackage{enumitem}
  \usepackage[T1]{fontenc}
  \usepackage{lmodern}
  \renewcommand{\familydefault}{\sfdefault}
  \setlength{\parindent}{0pt}
  \setlength{\parskip}{6pt}
  
  \begin{document}
  % Insert clean structured content here
  \end{document}
  ```
* **Strict Character Escaping:** Ensure all raw ampersands (`&` -> `\&`), percentage signs (`%` -> `\%`), and underscores (`_` -> `\_`) present in the job description text are fully escaped before rendering the code block.

## Output Target & Directory Structure
Within the pre-existing `[Company Name] — [Job Role]` folder created in Step 1, generate and save the following files:

1. **`Job_Description.md`** - The cleaned, standardized markdown text block.
2. **`Job_Description.tex`** - The complete, standalone, ready-to-compile LaTeX source code block.

### # Local CLI Compilation Script
Conclude your output response by providing the exact direct local shell commands required to execute the PDF build via your local MikTeX compiler:

```powershell
cd "C:\Users\sagar\Documents\Claude Code JobSearch\[Company Name] — [Job Role]\"
pdflatex -interaction=nonstopmode -halt-on-error "Job_Description.tex"
pdflatex -interaction=nonstopmode -halt-on-error "Job_Description.tex"
```

---
### ATTACHMENTS FOR PROCESSING
[PASTE TARGET JOB DESCRIPTION HERE]
