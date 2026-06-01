# AI Job Search Pipeline: ATS Check, Resume Rewrite & Cover Letter Generation

## STEP 1 — ATS CHECK & RESUME ANALYSIS

### Inputs
- Detect the language of the job description (English or German).
- Based on the language, load the following files from `C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\`:
  - Base resume file (English or German version)
  - `Project Info.md`

### Scope — JD Sections to Analyze
Only extract requirements from candidate-facing sections (ignore company culture/benefits):
- *What you bring* / *Was du mitbringst*
- *Dein Profil*
- *What we expect from you*
- *Requirements / Qualifications*
- *Your background*

### ATS Scoring & Gap Analysis
Simulate an ATS check calibrated for the German market (Workday, SAP SuccessFactors, Personio, Haufe Talent). Provide a table breakdown (0–100 total):

| Category | Max Score | Evaluation Criteria |
| :--- | :---: | :--- |
| **Keywords & Terminology** | 25 | Hard-skill and tool name matches |
| **Experience Relevance** | 25 | Project/role alignment with JD |
| **Technical Skills** | 20 | Stack coverage vs. JD requirements |
| **Formatting & Parse** | 15 | Section headers, dates, structure |
| **Soft Skills & Language** | 15 | Required traits, German-market phrasing |

Immediately below the table, list the **specific gaps** pulling the score down.

### Improvement Framework (Strict Order)
Present these insights in this exact order:

1. **Bullet Point Density:** Identify if any CV section exceeds ideal scannability limits (Target: 2 bullets per project, max 3 if providing distinct quantified outcomes).
2. **Project Swap Recommendation:** Recommend which current CV projects to **remove** due to irrelevance, and which ones from `Project Info.md` to **add** (with a 1-line justification).
3. **Keyword Inventory:** Group missing keywords explicitly as: Hard Skills | Methodologies | Domain Terms.
4. **Technical Skills Tuning:**
   - **Skills to Add:** Technical skills verified in `Project Info.md` that you genuinely possess but are missing from the current resume and highly relevant to this JD.
   - **Skills to Remove:** Technical skills currently listed on the resume that are completely irrelevant to this JD and add unnecessary ATS noise.
5. **Quantified Outcomes:** Sourced from `Project Info.md`, identify 1–2 metrics (e.g., "processed N records", "reduced runtime by X%") to insert.

---

## STEP 2 — RESUME REWRITE & PDF GENERATION

### Output Target
- Create a folder named: `[Company Name] — [Job Role]`
- Generate a rewritten resume as a plain text `.md` file in that folder.

### Rewrite Strategy & Layout Typography
Maintain the base resume's original structure, headers, layout, and date conventions, applying these strict architectural and formatting rules:

- **Summary (Max 4 lines):** Frame experience honestly as project-based on a modern stack. Do not imply industry/professional seniority.
- **Technical Skills:** Synchronize directly with the JD based on the Tuning list from Step 1. Inject missing verified skills and drop irrelevant ones.
  - *Formatting:* Category labels must be **bold**, normal size, and **not italic**. Target skills must be rendered in standard regular font.
- **Projects:** Feature **exactly 4 high-quality projects** from `Project Info.md` mapped to the JD. Apply a strict 2-bullet baseline per project (max 3 only if adding a distinct metric).
  - *Formatting:* Tools used must be grouped on a completely separate line formatted in *small italic*.
- **Professional Experience:**
  - *Formatting:* Company name and date must sit on the same line, with the date pulled completely right-aligned. The corresponding job title must be placed on the next line down formatted in *small italic*.
- **Education:**
  - *Formatting:* The degree title must be **bold**, the university name must be in *small italic*, and the completion date must be right-aligned.
- **Language Alignment:** If the JD is in German, output the resume completely in German (or match the bilingual convention of the base).
- **Parsing Cleanliness:** Use plain section headers. No icons, tables, columns, or visual clutter in the Markdown output.

### PDF Compilation & Spacing

Format the rewritten output using the Jake Ryan CV LaTeX template (`.tex`), applying these spacing configurations before rendering:

**Page & Margin Settings:**
- Set all margins to `0.5in` via `\usepackage[margin=0.5in]{geometry}`.
- The resume may span **up to 1.5 pages**. Do NOT compress content to force a single page. Readability takes priority over length.

**Vertical Breathing Room — apply all of the following:**
- Add `\vspace{6pt}` after every major section heading (ZUSAMMENFASSUNG, AUSBILDUNG, TECHNISCHE FÄHIGKEITEN, PROJEKTE, BERUFSERFAHRUNG, SPRACHEN).
- Set `\itemsep=3pt` inside all `itemize` environments (bullet lists) to give bullets light vertical separation rather than stacking them flush.
- Do **not** use negative `\vspace` anywhere. Do **not** set `\itemsep` to a negative value.

**Goal:** The finished PDF should feel open and easy to scan. A recruiter glancing at it for 6 seconds should be able to locate any section instantly without squinting.

- Export as a PDF into the company folder.
- Pdflatex / miktex is installed locally. Use it

---

## STEP 3 — COVER LETTER GENERATION

### Structural Format
Write the cover letter in the language of the JD following the standard German business letter layout (*Geschäftsbrief*):
- **Sender Block (Top Left):** Full name, address, phone, email.
- **Recipient Block:** Company name, hiring manager name (if known), address.
- **Date (Right-Aligned):** City, DD. Month YYYY (e.g., Berlin, 30. Mai 2026).
- **Subject Line (*Betreff*):** Bold, single-line stating the exact target role.
- **Opening:** Salutation tailored to the hiring manager, or "Sehr geehrte Damen und Herren,".
- **Body:** **Maximum of 4 paragraphs** (Target: 250–300 high-impact words; must fit entirely on one A4 page). Each paragraph must be followed by a full blank line — do not run paragraphs flush against one another.
- **Closing:** "Mit freundlichen Grüßen" followed by your full name.

### Narrative Content Rules
- **Tone:** Direct and objective. Ban flat corporate flattery and emotional clichés ("thrilled", "passionate", "love the opportunity").
- **Evidence-Based:** Ground every single technical claim in specific project metrics from `Project Info.md`.
- **Transparency:** Clearly present tech stack competence as intensive project-based experience rather than corporate tenure.
- **Context Integration:** Integrate these points naturally:
  - Currently finishing B1 German language studies (A2 fully completed) to show active integration.
  - Actively building proficiency with local LLMs, RAG frameworks, and LangGraph architectures.
  - Point to the full open-source project portfolio available on GitHub.

### AI Humanization & Styling
- Pass the initial draft through the humanizer skill path: `/mnt/skills/user/humanizer/SKILL.md`.
- Eliminate predictable AI stylistic markers: over-indexing on em-dashes, repetitive conjunctive setups ("Furthermore", "Moreover"), rule-of-three list patterns, or promotional introductory hooks.

### LaTeX Letter Layout
- Margins: `1in` on all sides.
- Font size: `12pt`, fully justified text, matching the resume's font family.
- **Paragraph spacing:** Use `\setlength{\parskip}{10pt}` so every paragraph is separated by a clear visible gap. Do **not** indent paragraphs (`\setlength{\parindent}{0pt}`).
- Export both the clean `.md` draft and the compiled LaTeX PDF to the target company folder.

- Pdflatex / miktex is installed locally. Use it

---

**Job description to process:**
[PASTE JOB DESCRIPTION HERE]
