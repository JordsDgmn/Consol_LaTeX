# TENCON 2026 Conference Paper - Project Plan

**Conference:** IEEE TENCON 2026 (IEEE Region 10 Annual International Conference)  
**Submission Deadline:** TBD (to be confirmed)  
**Date Created:** May 6, 2026  
**Status:** Planning Phase

---

## 📋 SUBMISSION REQUIREMENTS

### Paper Specifications
- **Length:** 3-5 pages
- **Format:** IEEE Conference Style Format
- **Page Size:** A4
- **Language:** English
- **File Format for Submission:** PDF (via EDAS platform)
- **Review Type:** Single-blind review

### Similarity Policy
- **Maximum Allowed Similarity:** <30%
- **Action if ≥30%:** Paper will be automatically dropped
- **Tool:** Will use IEEE PDF eXpress for final checking

### AI & Content Policy
- **AI Disclosure Required:** YES (in Acknowledgements section)
- **Scope:** Text, figures, images, code
- **Details Required:**
  - AI system name/identity
  - Specific sections using AI-generated content
  - Brief explanation of AI usage level
- **Exception:** Grammar/editing tools typically don't require disclosure (but recommended)

---

## 🏗️ REQUIRED TEMPLATES

### Template Sources (IEEE Official)
- **LaTeX Template:** IEEE CIS (Computational Intelligence Society) version
  - Available at: https://www.overleaf.com/gallery/tagged/ieee-official
  - Conference mode: REQUIRED
- **Alternative:** Microsoft Word template (A4)
- **Bibliography Files:** Separate BibTeX files provided

### Template Location
- **Status:** Should be in "Conference Paper TENCON 2026" folder
- **Current Status:** ⚠️ FOLDER NOT FOUND - needs creation/verification

---

## 📰 PUBLICATION & PRESENTATION REQUIREMENTS

### Publication Path
1. Paper accepted & presented at TENCON 2026
2. ✅ Submitted to IEEEXplore Digital Library
3. ✅ Published in conference proceedings

### No-Show Policy
- **Registration:** Author MUST register for conference
- **Presentation:** Paper MUST be presented in-person by an author
- **Consequence:** Non-presented papers removed from proceedings before IEEEXplore publication
- **Refunds:** No refunds for non-presented papers

### IEEE PDF eXpress Requirements
- **Portal:** https://ieee-pdf-express.org/
- **Conference ID:** 69637X
- **Portal Opens:** March 1, 2026 (for TENCON 2026)
- **File Conversion:** Up to 20 source files per paper ID
- **PDF Checking:** Up to 10 PDF files per paper ID
- **Account Creation:** Required for first-time users

---

## 💡 RESEARCH CONTENT - CONSOL PROJECT

### Paper Topic
**Suggested Focus:** SimCSE-Based Semantic Assessment for Self-Learning Recognition System

### Key Contributions to Highlight (from Thesis)
1. **Novel Assessment Method:** SimCSE for educational semantic similarity
2. **Technical Implementation:** BERT-based architecture with educational dataset
3. **User Experience:** Gamification + progress tracking integration
4. **Validation Results:**
   - Scoring accuracy: 9.54 point mean deviation (n=5)
   - User satisfaction: 87.5/100 SUS score (n=7)
   - Recommendation likelihood: 94% (n=7)

### Important Caveats for Conference Paper
⚠️ **Must address small sample size limitations:**
- Explicitly state n=5 for scoring validation, n=7 for usability
- Qualify all claims with "preliminary findings"
- Avoid definitive language about generalizability
- Mention 3-day evaluation period constraint

⚠️ **Technical limitations to acknowledge:**
- 512-token context size constraint (BERT limitation)
- Truncation implications for longer documents
- Relative positions in search results methodology

### Sections to Include (Typical IEEE Conference Format)
1. **Introduction** - Problem statement & motivation
2. **Related Work** - RRL summary (concise for 3-5 pages)
3. **Methodology** - System architecture & SimCSE implementation
4. **Evaluation** - User testing & scoring validation (with caveats)
5. **Results** - Key metrics with sample size qualifications
6. **Conclusion** - Contributions & future work
7. **References** - IEEE format

---

## 🔧 TECHNICAL SETUP

### LaTeX Compilation
- **Compiler:** pdflatex
- **Template Mode:** Conference mode (NOT journal mode)
- **Output:** cs_thesis_main.pdf → conference_paper_tencon2026.pdf

### Folder Structure (To Create)
```
Conference Paper TENCON 2026/
├── tencon2026_paper.tex          # Main document
├── sections/
│   ├── abstract.tex
│   ├── introduction.tex
│   ├── related_work.tex
│   ├── methodology.tex
│   ├── evaluation.tex
│   ├── results.tex
│   ├── conclusion.tex
│   └── references.tex
├── images/
│   ├── system_architecture.png
│   ├── results_chart.png
│   └── [other figures]
├── tencon2026.bib                # Bibliography file (IEEE format)
└── ieee-conf.cls                 # IEEE conference class file
```

---

## 📝 AI DISCLOSURE STATEMENT (TO ADD)

Based on IEEE policy, the Acknowledgements section must include:

```
Acknowledgement Example Format:
"The authors acknowledge the use of [AI system name] for [specific purpose], 
including [sections/content type affected]. This tool was used to [brief 
explanation of usage level]."
```

**Example:** "GitHub Copilot was used for code snippet generation in Section 4 (Implementation) and portions of literature review structure. The system was used as a coding assistant at the statement/function level."

---

## ✅ PRE-SUBMISSION CHECKLIST

- [ ] Conference paper draft completed (3-5 pages)
- [ ] All guidance text from IEEE template removed
- [ ] Sample size limitations clearly stated throughout
- [ ] AI disclosure added to Acknowledgements section
- [ ] All figures have IEEE-compliant captions & labels
- [ ] References formatted in IEEE conference style
- [ ] Similarity check performed (<30% required)
- [ ] PDF generated via IEEE PDF eXpress
- [ ] Final PDF reviewed for formatting errors
- [ ] Author registration completed
- [ ] Submission made via EDAS platform

---

## 📅 IMPORTANT DATES & DEADLINES

| Item | Date | Status |
|------|------|--------|
| PDF eXpress Portal Opens | March 1, 2026 | Passed |
| IEEE PDF eXpress Deadline | TBD | Pending |
| Paper Submission Deadline | TBD | Pending |
| Acceptance Notification | TBD | Pending |
| Camera-Ready Deadline | TBD | Pending |
| Conference Dates | TBD | Pending |
| Conference Registration | Must complete before presentation | TBD |

---

## 📚 REFERENCE MATERIALS

### IEEE Templates & Guidelines
- Main page: https://www.ieee.org/conferences/templates/
- Overleaf Gallery: https://www.overleaf.com/gallery/tagged/ieee-official
- PDF eXpress: https://ieee-pdf-express.org/
- Submission Platform: EDAS (Electronic Document Availability System)

### TENCON 2026 Specific
- Conference ID (PDF eXpress): **69637X**
- Expected Publication: IEEEXplore Digital Library

---

## 🎯 KEY DECISION POINTS

1. **Format Decision:** Use IEEE LaTeX template (conference mode)
2. **Content Focus:** Emphasis on validation methodology despite small sample
3. **Length Target:** Aim for 4-5 pages to maximize content
4. **Novelty Angle:** SimCSE application to educational assessment
5. **Caveats Approach:** Integrate limitations naturally rather than as afterthought
6. **AI Disclosure:** Include specific list of tools used for paper creation

---

## 📌 NEXT STEPS

1. ✅ Create comprehensive context document (THIS FILE)
2. ⏳ Set up folder structure for conference paper project
3. ⏳ Adapt thesis content to 3-5 page conference format
4. ⏳ Select 2-3 key figures from thesis for conference paper
5. ⏳ Condense References section to essential citations
6. ⏳ Draft AI disclosure statement
7. ⏳ Check similarity via plagiarism detection tool
8. ⏳ Compile final PDF via IEEE PDF eXpress
9. ⏳ Submit via EDAS platform

---

**Notes:**
- This is a distilled version of the full thesis - focus on contributions, not comprehensive methodology
- Conference papers are typically position/contribution papers, not exhaustive technical documentation
- The small sample size is acknowledged but should not overshadow the novelty of the approach
- Ensure compliance with IEEE formatting at every stage to avoid rejection
