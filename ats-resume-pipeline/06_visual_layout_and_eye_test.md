# Pipeline Step 6: Visual Layout & Human "Eye Test" Audit

## Objective
Critique the raw text, structural layout, and density of the tailored resume to ensure it maximizes visual ergonomics, maintains a high scannability index, and passes the human recruiter's 6-second "eye test" without causing cognitive fatigue. If visual layout adjustments are required, output an optimized, standalone secondary layout file with a `_v2` suffix and compile it directly to PDF so the user can easily contrast and choose between the two final visual versions.

## Inputs
- **Tailored Resume:** [PASTE CONTENT OF THE GENERATED TAILORED RESUME (.md or .tex) AT THE BOTTOM]
- **Target Job Description (JD):** [PASTE TARGET JOB DESCRIPTION AT THE BOTTOM]

## Execution Rules & Diagnostic Criteria

Evaluate the input resume against the following human-reading constraints:

### 1. Page-Split & Boundary Integrity
* Verify that no single logical section (e.g., a specific project or a professional experience entry) is split awkwardly across a page boundary. 
* Flag any instance where an entry's title sits at the bottom of a page while its descriptive bullet points are forced onto the next page.

### 2. Cognitive Load & Density Audit
* **Summary Block:** Ensure the introductory summary is a clean, punchy narrative statement (Max 4 lines). It must not be artificially padded with a repetitive, comma-separated list of technical tools that are already explicitly listed in the skills section.
* **Technical Skills Matrix:** Check if the technical skills block looks like a dense paragraph. If a single category row wraps past 2 full lines, it must be pruned down to the definitive high-priority keywords matching the target JD.
* **Sentence & Bullet Wrapping:** Audit the physical length of individual bullet points. If a single bullet point wraps onto a 3rd line, it drops scannability by 40%. It must be refactored to be more concise.

### 3. Structural Balance, Layout & Scannability
* **Education Section:** Audit the formatting layout. Verify that the degree title is **bold**, the university name is in *small italic*, and the completion date is perfectly right-aligned.
* **Projects Section:** Ensure each project name and its accompanying tools array start on the **exact same line** (e.g., `\resumeProject{Project Name} \projectTools{Tools}`). Flag any instances where tools wrap to a separate baseline unnecessarily or look disconnected.
* **Typographic Rhythm:** Ensure a consistent typographic rhythm: every project entry should ideally maintain a strict baseline of 2 bullet points (max 3 only if delivering a separate, major quantified metric).
* **Section Balance:** Check for visual lopsidedness (e.g., if one professional experience entry has 5 dense bullets while another has only 1 vague bullet).

## Output Target & Directory Structure
Within the pre-existing `[Company Name] — [Job Role]` folder created in Step 1, generate and orchestrate the following outputs:

### 1. Layout Audit Report (`Layout_Audit_Report.md`)
An explicit markdown document matching this structural layout:

#### # Eye Test Diagnostic Table

| Layout Element | Visual Status (Pass / Fail / Borderline) | Specific Typographical Detractors & Feedback |
| :--- | :---: | :--- |
| **Page-Boundary Splits** | | |
| **Summary Cognitive Load** | | |
| **Skills Block Density** | | |
| **Bullet Wrap & Line Length** | | |
| **Section Layout Balance** | | |
| **Education & Project Inline Formatting** | | |

#### # Direct Visual Refactoring Actions
Provide an explicit, bulleted blueprint detailing the exact text adjustments required to fix any flagged layout failures (e.g., prune directives, inline tools structural layout fixes, `\clearpage` flags, or `\vspace` modifications).

### 2. Optimized Alternate LaTeX Source Code Block (`_v2.tex`)
If any layout changes, spacing corrections, formatting fixes, or text-trims are advised above, **you must output a completely rewritten, standalone, production-ready LaTeX code block utilizing the version 2 suffix naming convention**: `SAGAR_MARTHANDAN_Resume_v2.tex`. This preserves the old baseline version entirely untouched.

### 3. Compiled Alternate PDF File Target (`_v2.pdf`)
Provide clear instructions to trigger the generation of **`SAGAR_MARTHANDAN_Resume_v2.pdf`** using the compilation block below so that the final PDF asset sits directly inside the company directory alongside the original version, giving the user two complete options to select from.

### # Local CLI Compilation Script
Conclude your output response by providing the exact local shell commands required to execute the dual-pass PDF build for the new `_v2` document via your local MikTeX compiler:

```powershell
cd "C:\Users\sagar\Documents\Claude Code JobSearch\[Company Name] — [Job Role]\"
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Resume_v2.tex"
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Resume_v2.tex"
