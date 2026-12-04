# TENCON 2026 Conference Paper - Folder Guide

## Folder Structure

```
Conference Paper TENCON 2026/
├── README.md                     # This file
├── tencon2026_paper.tex          # Main LaTeX document (to create)
├── tencon2026.bib                # Bibliography file - IEEE format (to create)
├── sections/                     # Individual LaTeX section files
│   ├── abstract.tex              # Abstract (to create)
│   ├── introduction.tex           # Introduction section
│   ├── related_work.tex           # Literature review
│   ├── methodology.tex            # System design & SimCSE impl
│   ├── evaluation.tex             # Evaluation methodology
│   ├── results.tex                # Results & discussion
│   ├── conclusion.tex             # Conclusions & future work
│   └── acknowledgements.tex       # Acknowledgements + AI disclosure
│
├── images/                       # Figures & diagrams
│   ├── system_architecture.png   # Core system architecture
│   ├── simcse_pipeline.png       # SimCSE processing pipeline
│   ├── results_scoring.png       # Scoring accuracy results
│   ├── results_usability.png     # Usability test results
│   └── evaluation_setup.png      # Study setup/methodology
│
└── [Generated during submission]
    ├── tencon2026_paper.pdf      # Final PDF for submission
    └── tencon2026_paper.log      # LaTeX compilation log
```

## File Status

| File | Status | Purpose |
|------|--------|---------|
| `tencon2026_paper.tex` | ❌ Not created | Main LaTeX document (entry point) |
| `sections/*.tex` | ❌ Not created | Individual paper sections |
| `tencon2026.bib` | ❌ Not created | IEEE-formatted bibliography |
| `images/*.png` | ⏳ To extract from thesis | Figures from thesis |

## Quick Start

### 1. Download IEEE LaTeX Template
```bash
# Option A: From Overleaf
Visit: https://www.overleaf.com/gallery/tagged/ieee-official
# Look for "IEEE Conference template"

# Option B: Manual download
# From TENCON 2026 submission page
# Extract to this folder
```

### 2. Main Document (tencon2026_paper.tex)
```latex
% Will include:
\documentclass[conference]{IEEEtran}
\usepackage[utf8]{inputenc}
% ... other packages

\begin{document}

% Title page
\title{SimCSE-Based Semantic Assessment for Educational Recall Recognition}
\author{[Author names]}

% Include sections
\input{sections/abstract}
\input{sections/introduction}
\input{sections/related_work}
\input{sections/methodology}
\input{sections/evaluation}
\input{sections/results}
\input{sections/conclusion}
\input{sections/acknowledgements}

% Bibliography
\bibliographystyle{IEEEtran}
\bibliography{tencon2026}

\end{document}
```

### 3. Compile
```bash
cd "Conference Paper TENCON 2026"
pdflatex -interaction=nonstopmode tencon2026_paper.tex
bibtex tencon2026
pdflatex -interaction=nonstopmode tencon2026_paper.tex
pdflatex -interaction=nonstopmode tencon2026_paper.tex
```

## Key Guidelines

### Paper Length
- **Target:** 4-5 pages (max allowed)
- **Format:** Includes tables, figures, references
- **Margin:** IEEE standard (0.75" all sides)

### Content Requirements
1. **Abstract:** 150-250 words, single paragraph
2. **Sections:** ~1 page each for I, II, III, IV, V
3. **Conclusion:** 0.5 page
4. **References:** Remaining space (typically 5-10 refs)

### Figure Guidelines
- **Max dimensions:** Standard IEEE (3-4 inches wide)
- **Resolution:** 300 DPI minimum
- **Format:** PNG, PDF, or EPS (vector preferred)
- **Captions:** IEEE font size 9pt, descriptive

### Sample Size Handling
✅ **MUST include in paper:**
- Explicitly state n=5 (scoring), n=7 (usability)
- Use "preliminary findings" and "proof-of-concept"
- Avoid "demonstrated," use "suggests" or "indicates"
- Frame limitations as opportunities for future work

### References
- **Format:** IEEE style (numeric in brackets [1], [2]...)
- **Tools:** Use BibTeX with `IEEEtran.bst`
- **Min/Max:** Typically 8-15 references for conference
- **Priority:** Key related work + methodology citations

---

## AI Disclosure Requirements

Add to Acknowledgements section:

```latex
\section*{Acknowledgments}

The authors acknowledge the use of [specific AI tools] for [purposes].

Example:
"GitHub Copilot was used for code snippet formatting in Section IV. 
Claude was used for literature organization in the research planning phase. 
Grammar checking tools (Grammarly) were used for copyediting."
```

---

## Before Final Submission

### Checklist
- [ ] All guidance text removed from IEEE template
- [ ] 3-5 page limit confirmed (use `\pagestyle` if needed)
- [ ] All figures have captions in IEEE style
- [ ] References formatted using IEEEtran style
- [ ] AI disclosure added to Acknowledgements
- [ ] Similarity check passed (<30%)
- [ ] PDF generated and viewable
- [ ] Compiled with warnings <10
- [ ] No compilation errors

### Similarity Check
```bash
1. Generate PDF version
2. Upload to plagiarism checker (Turnitin, IEEE PDF eXpress)
3. Ensure <30% similarity rating
4. Focus on: Introduction, Methodology, Discussion
   (Figures, References often have high "similarity")
```

---

## Important Dates

- **Submission Opens:** TBD
- **Submission Deadline:** TBD  
- **PDF eXpress ID:** 69637X
- **PDF eXpress Portal:** https://ieee-pdf-express.org/

---

## Notes

- Conference mode ONLY (NOT journal mode)
- DO NOT include page numbers (IEEE will add)
- DO NOT include author names in review copy (check template)
- Use [1], [2], [3] for citations (numeric bibliography)
- Margin must be uniform (0.75" typically)

---

**Paper Status:** Planning → Development → Review → Submission → Publication

