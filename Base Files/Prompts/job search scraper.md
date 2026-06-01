# Apify Job Search — Germany Data Roles

## Target Roles

Search each role separately:

- `"Data Engineer"`
- `"Data Analyst"`
- `"Analytics Engineer"`

---

## Apify Actors → Portals

| # | Actor | Portal URL |
|---|-------|------------|
| 1 | LinkedIn Jobs Search | https://www.linkedin.com/jobs/ |
| 2 | Indeed Scraper | https://de.indeed.com/ |
| 3 | XING Jobs Scraper | https://www.xing.com/jobs/find |
| 4 | Stepstone Scraper | https://www.stepstone.de/ |
| 5 | Web Scraper (generic) | https://www.kununu.com/de/jobs |

---

## Input Parameters

Apply the following to **all** actors:

| Parameter | Value |
|-----------|-------|
| Country / Location | Germany |
| Work Type | Full-Time |
| Experience Level | Entry Level, Junior, Mid-Level |
| Date Posted | Last 24 hours |
| Sort By | Date — Newest First |
| Language | English + German listings |

---

## Filtering Rules

| | Rule |
|-|------|
| ✅ | Only include postings from the **last 24 hours** |
| ✅ | Sort all results **newest → oldest** |
| ❌ | Exclude **reposted** listings (`isRepost = true` or duplicate URLs) |
| ❌ | Exclude **duplicates** across portals (deduplicate by Job Title + Company) |

---

## Output Dataset Fields

Map actor output to these standard columns:

| # | Field | Notes |
|---|-------|-------|
| 1 | `job_title` | Exact title from listing |
| 2 | `company` | Employer name |
| 3 | `location` | City + Remote / Hybrid / Onsite |
| 4 | `work_type` | Full-Time / Part-Time / Internship |
| 5 | `experience_level` | Entry / Junior / Mid |
| 6 | `date_posted` | ISO format: `YYYY-MM-DD` |
| 7 | `portal` | Source platform name |
| 8 | `apply_url` | Direct link to job posting |

---

## Final Output

Export as **`.xlsx`** with the following sheets:

| Sheet | Name | Contents |
|-------|------|----------|
| 1 | `All Jobs` | Full deduplicated list, sorted by `date_posted` |
| 2 | `LinkedIn` | Portal-specific results |
| 3 | `Indeed` | Portal-specific results |
| 4 | `XING` | Portal-specific results |
| 5 | `Stepstone` | Portal-specific results |
| 6 | `Kununu` | Portal-specific results |
