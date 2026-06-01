# Pipeline Step 2: Resume Rewrite & Jake Ryan LaTeX Mapping

## Objective
Generate a tailored resume in both clean Markdown (`.md`) and compiled Jake Ryan LaTeX format (`.tex`). The rewrite must explicitly execute the optimization strategy, project swaps, and keyword updates defined during the Step 1 analysis.

## Inputs
- **Base Files Directory:** `C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\Markdownfiles\`
- **Base Resume:** Load the corresponding language version (English or German) of `resume.md` from the directory above.
- **Project Portfolio:** Load `project_info.md` from the directory above.
- **Step 1 Strategy Document (`ATS_Report.md`):** [PASTE THE OUTPUT GENERATED FROM STEP 1 LOCATED IN YOUR CORRESPONDING COMPANY FOLDER]

## CRITICAL EXECUTION RULES

### 1. Step 1 Integration
You must directly execute the advice generated in the Step 1 Strategy Document:
- **Do not** keep irrelevant projects if Step 1 marked them for removal.
- **Do not** invent skills; inject the exact items listed under the "Skills to Add" section and drop those listed under "Skills to Remove".
- Integrate missing items listed in the "Keyword Inventory" naturally into the project bullet points.

### 2. Strict Language Alignment
- The entire rewritten resume (including job titles, project descriptions, skills category blocks, and summary statements) **MUST be written in the exact language of the target Job Description** as confirmed in the Step 1 report (e.g., completely in German if the JD is German, or completely in English if the JD is English), unless explicitly stated otherwise by a user override instruction.

## Layout Style & Structural Constraints
- **NO SECTION NUMBERING:** Do NOT include numeric prefixes in any section headers (e.g., do NOT generate "1 Summary", "2 Education"). Section titles must be plain, unnumbered uppercase words matching the base template.
- **Target Layout Length:** A breathable, professional **1.5-page layout** is ideal. Do not compress line spacing or crowd text elements; maintain organic margins and whitespace so the document remains highly scannable.
- **Summary Section (Max 4 lines):** Frame experience honestly as project-based on a modern data stack. Do not imply false corporate tenure or industry seniority.
- **Technical Skills Block:** Synchronize category lines directly with the Step 1 Tuning list. Category labels must be **bold**, standard text size, and *not italic* (e.g., **Programming & Query Languages:**). Target skills must follow in standard regular font.

### Professional Experience Layout & Typographical Architecture
To prevent the job title from rendering horizontally adjacent to or overlapping the right-aligned date block, execute this layout architecture strictly:
- **Line 1:** Company Name must be left-aligned, and the Date Range must be completely right-aligned. 
- **Line 2:** The corresponding Job Title/Position must be placed on a completely new line directly beneath the Company Name, left-aligned, and formatted in *small italic* (exactly one font size smaller than the company name).
- **LaTeX Implementation:** You must append a structural line break `\\[2pt]` immediately after the `\jobEntry{...}{...}` macro command call. This guarantees that the `\jobTitle{...}` block drops cleanly to the next line down rather than rendering on the same baseline as the right-aligned text.

- **Education Block:** The degree title must be **bold**, the university name must be in *small italic*, and the completion date must be right-aligned.
- **Parsing Cleanliness:** Use plain section headers. No icons, tables, columns, or visual clutter in the Markdown output.

## LaTeX Mapping Configuration
[cite_start]Format the rewritten output using the exact Jake Ryan CV LaTeX structure provided below[cite: 56]. [cite_start]Ensure the following custom macros and geometry frameworks from the baseline are structurally preserved and filled out[cite: 56]:

```latex
\documentclass[11pt,a4paper]{article}
\usepackage[margin=0.4in]{geometry}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{hyperref}
\usepackage[T1]{fontenc}
\usepackage{lmodern}

\pagestyle{empty}
\setlength{\parindent}{0pt}

\titleformat{\section}{\large\bfseries\uppercase}{}{0em}{}[\titlerule]
\titlespacing{\section}{0pt}{12pt}{6pt}

\newcommand{\resumeItem}[1]{\item[$\cdot$] {#1}}
\newcommand{\eduEntry}[3]{\textbf{#1} {\small\textit{#2}} \hfill {\small\textit{#3}}}
\newcommand{\resumeProject}[1]{\textbf{#1}}
\newcommand{\projectTools}[1]{{\small\textit{#1}}}
\newcommand{\jobEntry}[2]{\textbf{#1} \hfill #2}
\newcommand{\jobTitle}[1]{{\small\textit{#1}}}
```

*Example of correct entry pattern generation to enforce line isolation:*
```latex
\jobEntry{IBM India Private Ltd, India}{08/2014 -- 12/2018} \\[2pt]
\jobTitle{Systems Programmer L2 --- CICS Data \& Messaging Infrastructure}
```

[cite_start]Render project bullets using `\begin{itemize}[leftmargin=*,nosep]` filled with `\resumeItem{...}` entries[cite: 60]. [cite_start]Map the tools line using `\projectTools{...}` directly beneath the project title[cite: 60].

## Output Target & Directory Structure
Within the pre-existing `[Company Name] — [Job Role]` folder created in Step 1, output:
1. The completed, tailored plain text Markdown (`.md`) file.
2. The complete, ready-to-compile LaTeX (`.tex`) document code block.

---
### ATTACHMENTS FOR PROCESSING
[PASTE BASE RESUME FROM resume.md HERE]

[PASTE PROJECT PORTFOLIO FROM project_info.md HERE]

[PASTE STEP 1 OUTPUT (ATS_Report.md) HERE]
