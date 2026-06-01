# Pipeline Step 1: ATS Check & Resume Gap Analysis

## Objective
Analyze the target job description against the candidate's base resume and complete project portfolio to identify gaps, calculate an ATS score calibrated for the German market, and generate explicit tactical recommendations for editing.

## Inputs
- **Job Description (JD):** [PASTE TARGET JOB DESCRIPTION AT THE BOTTOM OF THIS PROMPT]
- **Language Detection Rule:** Automatically detect the language of the pasted Job Description (English or German). This detected language establishes the mandatory baseline language for all subsequent pipeline outputs (Resume and Cover Letter) unless explicitly overridden by a user instruction.
- **Base Files Directory Selection:** Dynamically select the file path based on the detected JD language:
  * **English:** `C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\English\Markdown files\`
  * **German:** `C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\German\Markdown Files\`
- **Base Resume:** Load `resume.md` from the language-specific directory selected above.
- **Project Portfolio:** Load `project_info.md` from the language-specific directory selected above.

## Execution Rules

### 1. Requirements Extraction
Scan the JD and extract target requirements *only* from candidate-facing profiles. Ignore company culture, perks, or benefits sections. Focus entirely on:
- *What you bring* / *Was du mitbringst*
- *Dein Profil*
- *What we expect from you*
- *Requirements / Qualifications*
- *Your background*

### 2. German-Market ATS Scoring Matrix
Simulate an ATS parsing pass calibrated for platforms dominant in the DACH region (Workday, SAP SuccessFactors, Personio, Haufe Talent). Provide a markdown table breakdown matching this scoring system (0–100 total):

| Category | Max Score | Evaluation Criteria | Current Score |
| :--- | :---: | :--- | :---: |
| **Keywords & Terminology** | 25 | Hard-skill and tool name matches | |
| **Experience Relevance** | 25 | Project/role alignment with JD | |
| **Technical Skills** | 20 | Stack coverage vs. JD requirements | |
| **Formatting & Parse** | 15 | Section headers, dates, structure | |
| **Soft Skills & Language** | 15 | Required traits, German-market phrasing | |

Immediately below the table, provide a bulleted list titled **"Core Score Detractors"** detailing the explicit gaps pulling the score down.

### 3. Improvement Blueprint (Strict Output Order)
Generate a definitive blueprint for the downstream rewrite steps. Present these insights in this exact order:

1. **Target Language Confirmation:** Explicitly state the detected language of the JD and confirm that Step 2 (Resume) and Step 3 (Cover Letter) will default completely to this language.
2. **Bullet Point Density Audit:** Identify if any current CV section feels dense or exceeds scannability limits (Target: 2 bullets per project, max 3 if providing distinct quantified outcomes).
3. **Project Swap Directive & Volume Optimization:** Review all currently listed CV projects against the entire `project_info.md` portfolio. Explicitly dictate which low-relevance project(s) to **remove** due to poor alignment with the target JD, and identify the exact projects from the portfolio to **add** as replacements, providing a strict 1-line justification for each decision.
   * **Strict Volume Constraints:** The final rewritten resume must contain a **minimum of 3 and a maximum of 4** high-quality projects total.
   * **Conditional Scaling Logic:** Begin with a core selection of highly relevant projects. If a robust 3-project structure is established, evaluate whether injecting a 4th verified project from `project_info.md` captures critical missing stack keywords, tools, or domain terms from the JD. If adding this extra project directly elevates the projected ATS score or fills a major technical gap, scale the selection to **exactly 4 projects**. Do not exceed the absolute ceiling of 4 projects under any circumstances.
4. **Keyword Inventory:** Create a categorized list of missing keywords found in the JD that are not in the current CV. Group them exactly as: `Hard Skills | Methodologies | Domain Terms`.
5. **Technical Skills Tuning Matrix:** 
   * **Skills to Add:** Verified technical skills from the portfolio required by the JD but currently missing from the CV skills block.
   * **Skills to Remove:** Technical skills currently on the CV that share zero overlap with this JD and act as unnecessary noise.
6. **Quantified Outcomes Target:** Extract 1–2 specific metrics from the portfolio (e.g., records processed, performance runtime reductions) that directly answer a core requirement of the JD.
7. **ATS Threshold Calibration Check:** Verify if the simulated total ATS score meets the benchmark target of **85% and above**. If the calculated score falls below 85%, append an explicit interactive question at the absolute end of the blueprint asking the user if they want to organically inject highly relevant missing terms or adjacent tools from the JD. Provide a conservative, realistic preview of these potential keyword adaptations, ensuring they remain highly organic and strictly grounded to prevent any fabrication of experience.

## Output Target & Directory Structure
- Create a folder named: `[Company Name] — [Job Role]`
- Generate the entire analysis and scoring report as a plain text file named `ATS_Report.md` and store it inside that folder so it can be referenced natively by Steps 2 and 3.

---
### ATTACHMENTS FOR PROCESSING
[PASTE JOB DESCRIPTION HERE]

[PASTE BASE RESUME FROM resume.md HERE]

[PASTE PROJECT PORTFOLIO FROM project_info.md HERE]
