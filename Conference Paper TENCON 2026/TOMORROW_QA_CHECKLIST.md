# Tomorrow's QA Checklist (May 16, 2026)

## Priority Review Items

### 1. Reference Verification
- [ ] **Cross-check references against thesis**
  - Ensure all 10 citations in `tencon2026.bib` match thesis bibliography exactly
  - Verify citation formatting (IEEE numeric style)
  - Check for any missing citations that should be included
  - Status: Not yet reviewed

### 2. Placeholder/Bracketed Content Cleanup
- [ ] **Scan entire paper for remaining placeholders**
  - Search for: `[TODO]`, `[PLACEHOLDER]`, `[CITATION NEEDED]`, `[INSERT]`, `{}`
  - Check methodology figures (currently LaTeX boxes)
  - Check evaluation section for incomplete content
  - Verify all section headers are final (not bracketed)
  - Status: Not yet reviewed

### 3. Em Dash Assessment
- [ ] **Evaluate em dashes (—) usage**
  - Current usage: Separating clauses, connecting related thoughts
  - Question: Do em dashes appear too AI-written or impersonal?
  - Consider alternatives: Replace with colons, semicolons, or period + new sentence
  - Examples to audit: Introduction, methodology, discussion sections
  - Status: Not yet reviewed

### 4. Redundancy & Repetition Check
- [ ] **Identify repetitive phrases or concepts**
  - Check for duplicate explanations of SimCSE mechanism
  - Verify each subsection adds new information (not recycled)
  - Scan for repeated result statistics or findings
  - Look for overlapping content between methodology and evaluation
  - Status: Not yet reviewed

### 5. Gamification vs. Engagement Positioning
- [ ] **Review related work section (Line count: ~35 lines)**
  - Current: Gamification mentioned as research area
  - Decision needed: Keep gamification focus OR pivot to broader engagement theme?
  - Rationale: Which aligns better with paper's core contribution (semantic similarity scoring)?
  - Impact: May affect how adaptive assessment positioning is framed
  - Status: **DECISION PENDING FROM USER**

### 6. Competitive Benchmarking
- [ ] **Compare against similar submissions**
  - Research: How do other TENCON papers structure adaptive assessment work?
  - Check: Similar sample sizes (n=5, n=7) - are our studies typical or underpowered?
  - Analyze: Do other papers qualify findings with "preliminary," "suggests," etc.?
  - Look for: Standard practices in usability reporting (SUS scores, participant counts)
  - Investigate: Past TENCON proceedings (2024, 2025) for methodology patterns
  - Status: Requires external research

---

## Files to Review Tomorrow

| File | Section | Focus |
|------|---------|-------|
| `tencon2026.bib` | Bibliography | Reference exact matching |
| `sections/introduction.tex` | Intro | Placeholder scan, em dash check |
| `sections/related_work.tex` | Related Work | Gamification decision, repetition check |
| `sections/methodology.tex` | Methods | Placeholder figures, redundancy |
| `sections/results.tex` | Results | Repetitive statistics, em dash usage |
| `sections/discussion.tex` | Discussion | Overlapping with results, em dash tone |
| `tencon2026_paper.tex` | Master | Overall placeholder cleanup |

---

## Actionable Questions

1. **Gamification Decision**: Keep focus on gamification as related work topic, or shift emphasis to learner engagement more broadly?
2. **Em Dash Tone**: Should we audit em dashes for AI-detection concerns, or are they acceptable academic style?
3. **Benchmarking**: Do you have access to past TENCON papers or similar IEEE conference submissions to compare methodology rigor?

---

## Notes

- **Deadline**: May 19, 2026 (4 days from tomorrow)
- **Current Status**: Paper content complete, author info inserted, LaTeX compiled (0 errors)
- **Next Milestone**: After QA review → Plagiarism check → PDF eXpress → EDAS submission
- **Blocking Task**: Keywords selection (5-7) still needed for EDAS metadata

---

**Created**: May 15, 2026 | **Review Date**: May 16, 2026
