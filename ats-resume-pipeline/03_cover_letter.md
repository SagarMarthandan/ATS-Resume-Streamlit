# Pipeline Step 3: Cover Letter Generation

## Objective
Generate a tailored cover letter in both clean Markdown (`.md`) and compiled LaTeX format based on the target job requirements and verified project metrics.

## Inputs
- **Job Description (JD):** [PASTE TARGET JOB DESCRIPTION AT THE BOTTOM]
- **Base Files Directory:** `C:\Users\sagar\Documents\Claude Code JobSearch\Base Files\Markdownfiles\`
- **Project Portfolio:** Load `project_info.md` from the directory above.
- **Step 1 Strategy Document (`ATS_Report.md`):** [PASTE THE OUTPUT GENERATED FROM STEP 1 LOCATED IN YOUR CORRESPONDING COMPANY FOLDER]

## Structural Format & Language Assignment
- **Strict Language Alignment:** The cover letter **MUST be written in the exact language of the target Job Description** as confirmed in the Step 1 report (e.g., completely in German if the JD is German, or completely in English if the JD is English), unless explicitly stated otherwise by a user override instruction.
- **Layout Standard:** Follow the formal standard German business letter layout structure (*Geschäftsbrief*), adapting the formatting text strings to English or German depending on the targeted language choice:
  - **Sender Block (Top Left):** Full name, address, phone, email.
  - **Recipient Block:** Company name, hiring manager name (if known), address.
  - **Date (Right-Aligned):** City, DD. Month YYYY (e.g., Berlin, 30. Mai 2026).
  - **Subject Line (*Betreff*):** Bold, single-line stating the exact target role.
  - **Opening:** Salutation tailored to the hiring manager, or standard formal language ("Sehr geehrte Damen und Herren," / "Dear Hiring Team,").
  - **Body:** **Maximum of 4 paragraphs** (Target: 250–300 high-impact words; must fit entirely on one A4 page).
  - **Closing:** Formal closing sign-off ("Mit freundlichen Grüßen" / "Sincerely") followed by your full name.

## Narrative Content Rules
- **Tone:** Direct and objective. Ban flat corporate flattery and emotional clichés ("thrilled", "passionate", "love the opportunity").
- **Evidence-Based:** Ground every single technical claim in specific project metrics sourced from the Project Portfolio (`project_info.md`) or the Step 1 Report.
- **Transparency:** Clearly present tech stack competence as intensive project-based experience rather than corporate tenure.
- **Context Integration:** Integrate these points naturally:
  - Currently finished B1 German language studies ( private - inlingua, planning for B2) to demonstrate proactive local integration.
  - Actively building proficiency with local LLMs, RAG frameworks, and LangGraph architectures.
  - Point to the full open-source project portfolio available on GitHub.

## AI Humanization & Styling Constraints
- Eliminate predictable AI stylistic markers: over-indexing on em-dashes, repetitive conjunctive setups ("Furthermore", "Moreover"), rule-of-three list patterns, or promotional introductory hooks.
- **LaTeX Letter Layout Requirements:**
  - Margins: Wide (`1in` on all sides via `\usepackage[margin=1in]{geometry}`).
  - [cite_start]Typography: `12pt` font size, fully justified text, matching the `lmodern` font family used in the resume template[cite: 56].

## Output Target & Directory Structure
Within the pre-existing `[Company Name] — [Job Role]` folder created in Step 1, output:
1. The completed, tailored Markdown (`.md`) text document.
2. The complete, ready-to-compile LaTeX (`.tex`) cover letter code block.

---
### ATTACHMENTS FOR PROCESSING
[PASTE JOB DESCRIPTION HERE]

[PASTE PROJECT PORTFOLIO FROM project_info.md HERE]

[PASTE STEP 1 OUTPUT (ATS_Report.md) HERE]
