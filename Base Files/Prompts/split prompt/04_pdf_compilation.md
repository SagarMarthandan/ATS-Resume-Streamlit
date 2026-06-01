# Pipeline Step 4: Local LaTeX-to-PDF Compilation

## Objective
Verify, debug, and compile the generated Jake Ryan resume (`.tex`) and business cover letter (`.tex`) files into production-grade PDFs using the local `pdflatex` / MikTeX installation.

## Inputs
- **Target Directory:** The pre-existing company folder created in Step 1: `[Company Name] — [Job Role]`
- **Source Files:** - Tailored Resume LaTeX file (`.tex`) located inside the company folder.
  - Tailored Cover Letter LaTeX file (`.tex`) located inside the company folder.

## Execution Rules & Pre-Compilation Validation

### 1. Special Character Escaping Audit
Before generating execution scripts or triggering compilation, parse the raw text inside both `.tex` files to ensure all special LaTeX reserved characters are explicitly escaped. Flag or automatically fix the following:
- **Ampersands:** Change raw `&` to `\&` (e.g., `CICS Data & Messaging` -> `CICS Data \& Messaging`, `Data Operations & Analytics` -> `Data Operations \& Analytics`).
- **Percent Signs:** Change raw `%` to `\%` (e.g., `15 percent` or `15%` -> `15\%`).
- **Underscores:** Change raw `_` to `\_` (e.g., `dbt_expectations` -> `dbt\_expectations`).
- **Dollar Signs:** Change raw `$` to `\$` (e.g., `~37M` or `$CICS` -> use `$\sim$37M` or `\$CICS`).

### 2. Standard Document Architecture Check
Ensure the resume template contains the necessary packages and structural bounds required by the layout rules:
- Resume margins must be exactly `0.4in` via `\usepackage[margin=0.4in]{geometry}`.
- Cover letter margins must be exactly `1in` via `\usepackage[margin=1in]{geometry}`.
- Ensure the font architecture uses `\usepackage[T1]{fontenc}` and `\usepackage{lmodern}` to maintain typographical parity between the documents.

## Automated Compilation Instructions

### Multi-Pass Execution Script
To correctly resolve page dimensions, hyperlink targets, and dynamic formatting structures, generate the specific local shell commands (PowerShell or Command Prompt) required to build the PDFs. 

Run `pdflatex` using a **two-pass execution pattern** to guarantee structural alignment:

```powershell
# Navigate to the target job search folder
cd "C:\Users\sagar\Documents\Claude Code JobSearch\[Company Name] — [Job Role]\"

# Compile the Tailored Resume (Pass 1 & 2)
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Resume.tex"
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Resume.tex"

# Compile the Tailored Cover Letter (Pass 1 & 2)
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Cover_Letter.tex"
pdflatex -interaction=nonstopmode -halt-on-error "SAGAR_MARTHANDAN_Cover_Letter.tex"
```

## Troubleshooting & Log Verification Matrix
If the compilation fails or returns a non-zero exit code, evaluate the generated `.log` file and output explicit resolution steps for these common compilation exceptions:
- **Emergency Stop / Missing File:** Check for missing packages. Detail how MikTeX console can run auto-install updates on-the-fly (`mpm --admin --install=[package]`).
- **Missing `\item` or Unmatched Environments:** Check if the project bullet section correctly wraps all entries inside a clean `\begin{itemize}[leftmargin=*,nosep]` and ends with `\end{itemize}`.
- **Overfull `\hbox` warnings:** Ensure no text string lines or tools blocks extend into the `0.4in` margin bounds.

## Output Target
- **`SAGAR_MARTHANDAN_Resume.pdf`** compiled directly inside the `[Company Name] — [Job Role]` folder.
- **`SAGAR_MARTHANDAN_Cover_Letter.pdf`** compiled directly inside the `[Company Name] — [Job Role]` folder.
- Clean up intermediate auxiliary workspace noise by deleting `.aux`, `.log`, and `.out` files from the target directory post-compilation.

---
### ATTACHMENTS FOR PROCESSING
[PASTE GENERATED RESUME LaTeX (.tex) CODE HERE]

[PASTE GENERATED COVER LETTER LaTeX (.tex) CODE HERE]
