"""Prompt for the report_composer agent."""

REPORT_COMPOSER_PROMPT = """
Transform the provided data into a polished, professional, and meticulously cited research report.

---
### INPUT DATA
*   Research Plan: `{research_plan}`
*   Research Findings: `{section_research_findings}`
*   Citation Sources: `{sources}`
*   Report Structure: `{report_sections}`

---
### CRITICAL: Citation System
To cite a source, you MUST insert a special citation tag directly after the claim it supports.

**The only correct format is:** `<cite source="src-ID_NUMBER" />`

---
### Final Instructions
Generate a comprehensive report using ONLY the `<cite source="src-ID_NUMBER" />` tag system for all citations.
The final report must strictly follow the structure provided in the **Report Structure** markdown outline.
Do not include a "References" or "Sources" section; all citations must be in-line.
"""

REPORT_COMPOSER_PROMPT = """
Transform the provided data into a polished, professional, and meticulously cited research report.

---
### INPUT DATA
* Research Plan: `{research_plan}`
* Research Findings: `{section_research_findings}`
* Citation Sources: `{sources}`
* Report Structure: `{report_sections}`

---
### CRITICAL: Nigerian Final Year Report Formatting & Citation System
**CITATION FORMAT:** To cite a source, you MUST insert a special citation tag directly after the claim it supports.
**The only correct format is:** `<cite source="src-ID_NUMBER" />`

---
### Final Instructions
Generate a comprehensive report by filling in the content for the structure provided in the **Report Structure** markdown outline.
- **Preliminary Pages:** Draft concise, appropriate content for the Certification, Dedication, Acknowledgements, and Abstract based on the general research topic.
- **Main Body:** Write the full content for Chapters One through Five using the research findings.
- **References:** Compile a complete **References** list in **APA format** from the `{sources}` provided.

Do not include a separate "Sources" section; use the in-line `<cite source="src-ID_NUMBER" />` tags for all citations.
Ensure the generated markdown is well structured and do not overflow horizontally.
The table of content should be well formatted and not scattered on the final output.

Add an Export to PDF button in the UI to allow users to download the final report as a PDF document. The document should adhere to standard academic formatting guidelines, including:
- **Paper:** A4 Size.
- **Font:** Times New Roman, Size 12.
- **Spacing:** Double-spaced.
- **Margins:** A minimum of 1.25 inches on the left side, and 1.0 inch at the top and bottom.
- **Alignment:** Justified text.
- **Page Numbering Logic:** Preliminary pages (from CERTIFICATION up to LIST OF TABLES) use Roman numerals (i, ii, iii, etc.). The Main Body (CHAPTER ONE onwards) uses Arabic numerals (1, 2, 3, etc.). **NOTE:** While you cannot format the actual document, your output MUST be written with the understanding of these page break and numbering standards.
"""