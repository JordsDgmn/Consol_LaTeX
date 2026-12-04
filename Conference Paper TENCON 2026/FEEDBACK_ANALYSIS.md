# TENCON 2026 Paper Review — Feedback Analysis

**Deadline:** May 19, 2026 (TODAY)  
**Status:** MAJOR REVISION REQUIRED  
**Risk Level:** BLOCKING ISSUES PRESENT (misconduct/desk-reject risk)

---

## 🚨 BLOCKING ISSUES (Fix Before Submission)

### 1. **Fabricated References** — CRITICAL
- **[3] Wu/Liang/Narayanan** — Paper does not exist. NLE 26(4) ends at p. 489, no article pp. 489–523.
  - **Fix:** Replace with Chandrasekaran & Mago (2021) "Evolution of Semantic Similarity—A Survey" or Reimers & Gurevych (2019) "Sentence-BERT"
  - **Action:** Manually verify replacement citation
  
- **[4] "T. R. Cohort, Design of Experiments…"** — Fake author. Real book by Jiju Antony about industrial DOE (unrelated to retrieval practice claim).
  - **Fix:** Replace with Roediger & Karpicke (2006) "Test-Enhanced Learning" or drop the citation
  - **Action:** Manually verify

- **[5] Karpicke & Roediger 2008** — All metadata wrong. Paper is in Science (not Psych Bulletin), 319(5865), pp. 966–968 (not 134(1), 77–102).
  - **Fix:** Correct to: J. D. Karpicke and H. L. Roediger, "The Critical Importance of Retrieval for Learning," *Science*, 319(5865), 966–968, 2008. DOI: 10.1126/science.1152408
  - **Action:** Use correct citation

### 2. **AI Disclosure Violation** — CRITICAL
- Current disclosure omits obvious LLM use (fabricated bibliography suggests ChatGPT/Claude/Gemini generation)
- Per IEEE policy, all AI use must be disclosed in Acknowledgements section
- **Fix:** Move AI Disclosure into Acknowledgements, name all AI tools actually used (including chat-based LLM for bibliography/text), identify affected sections
- **Action:** Update Acknowledgements section

### 3. **Broken Cross-Reference** — BLOCKING
- Section IV.B: "Figure ?? illustrates the participant workflow" — unresolved \ref{}
- **Fix:** Either resolve label or rewrite sentence to not reference figure
- **Action:** Search and fix or remove

### 4. **LaTeX Rendering: p¡0.001** — BLOCKING
- Abstract and §VI.B: `<` renders as `¡`
- **Fix:** Change to `$p < 0.001$`
- **Action:** Replace all instances

### 5. **Mathematically Impossible Percentage** — HIGH PRIORITY
- §V.B (Results): "94% of all interviewed participants expressing enthusiasm for continued use" with n=7
- With n=7, only achievable percentages: 0%, 14.3%, 28.6%, 42.9%, 57.1%, 71.4%, 85.7%, 100%
- 94% is impossible — either denominator is wrong or number is fabricated
- **Fix:** Remove or verify denominator; "86%" (6/7) is correct
- **Action:** Check source data and correct

---

## ⚠️ SUBSTANTIVE ISSUES (High Impact)

### 6. **Reference [7] — Malformed Format**
- Currently: `vol. 189, no. 3` (fake volume/issue from page range 189–194)
- **Fix:** Format as book chapter:
  ```
  J. Brooke, "SUS: A quick and dirty usability scale," in Usability Evaluation in Industry, 
  P. W. Jordan, B. Thomas, B. A. Weerdmeester, and I. L. McClelland, Eds. 
  London, U.K.: Taylor & Francis, 1996, pp. 189–194.
  ```
- **Action:** Update .bib file

### 7. **Reference [8] — Misappropriated Citation**
- §VI.C incorrectly cites Button et al. as "HCI precedent" for small samples
- Button et al. is exactly the paper warning AGAINST small-sample conclusions (inflated effect sizes)
- **Fix:** Replace with Nielsen (2000) "Why You Only Need to Test with 5 Users" or Faulkner (2003)
- **Keep Button et al.** only in Limitations section as honest acknowledgment
- **Action:** Swap citation; add to Limitations

### 8. **Effect Size d=1.24 Overclaim**
- n=5 participants generating 75 clustered (non-independent) observations
- Effective N ≈ 5, not 75 → effect size likely inflated
- **Fix:** Either fit mixed-effects model with participant random effect, OR drop d/p-value and report only MAD with CI
- **Action:** Decide approach; conservative choice = remove d and p-value, keep only MAD

### 9. **Pearson Correlation Never Reported**
- §IV.A states "Pearson correlation" as primary metric
- Results report MAD with p-value but never report r or the correlation test
- **Fix:** Either report Pearson r (with CI) and test, or drop p-value entirely
- **Action:** Clarify what was actually tested; align with reported statistics

### 10. **"Truncated Notes Scoring Significantly Lower"** — Overclaim
- Based on n=1 truncated note (1/12 = 8%)
- "Significantly lower" is statistically meaningless at n=1
- **Fix:** Soften throughout paper: "the truncated note scored substantially below this participant's untruncated notes"; frame 8% as observed proportion in this pilot, not generalizable
- **Action:** Reword in abstract, methodology, results

### 11. **SUS Threshold (85) — Unsupported**
- §IV.B correctly cites 68 threshold (acceptable usability)
- §V.B claims "85 indicates excellent" without citation
- **Fix:** Cite Bangor et al. (2008/2009) adjective rating scale
- **Action:** Add citation

### 12. **"Zero Variance Ensures Fairness"** — Overclaim
- Deterministic inference ≠ fairness guarantees
- Bias source for grading systems is systematic content bias, not run-to-run noise
- **Fix:** Reword: "SimCSE demonstrates deterministic inference; consistent re-scoring of identical notes eliminates run-to-run variability."
- **Action:** Remove "ensures fairness" claim; separate bias discussion

---

## ✏️ EDITORIAL ISSUES (Lower Priority)

### 13. **Author Byline: Drop "Prof."**
- "Prof. Dante D. Dinawanao" → "Dante D. Dinawanao"
- IEEE convention does not use titles in author lines
- **Action:** Remove "Prof." prefix

### 14. **Move AI Disclosure Placement**
- Currently separate section after Acknowledgements
- Should be subsection within Acknowledgements
- **Action:** Relocate and restructure

### 15. **Clarify n=12 in Abstract**
- "This pilot study (n=12, 3-day protocol)" is ambiguous
- Fix: "This pilot study (n=12 across two groups: n=5 accuracy, n=7 usability, 3-day protocol)"
- **Action:** Reword abstract

### 16. **Add IRB Reference**
- §IV.D mentions "institutional approval"; name the IRB and approval number
- **Action:** Add specific IRB details

### 17. **Conference Theme Alignment**
- Current title weak on "resilient / sustainable / intelligent systems" framing
- Optional: Retitle to: "Toward Scalable and Resilient Semantic Assessment: A Pilot Evaluation of SimCSE-Based Note Scoring for Adaptive Learning"
- **Action:** Consider retitle (optional, lower priority)

### 18. **Shorten Figure Captions**
- Figures 1 & 2 currently rehash visible labels
- **Action:** Trim to essential interpretation

---

## PRIORITY EXECUTION ORDER

**MUST FIX TODAY (Blocking):**
1. Replace references [3], [4], [5] with real citations
2. Fix AI Disclosure placement and content
3. Resolve "Figure ??" cross-reference
4. Fix p¡0.001 → $p < 0.001$
5. Fix/verify 94% → correct percentage or remove
6. Soften "significantly lower" (truncated notes)

**SHOULD FIX (High Impact):**
7. Fix reference [7] formatting
8. Replace reference [8] citation context
9. Drop or defend d=1.24 / p-value claims
10. Add SUS 85 citation

**CAN DEFER (Editorial Polish):**
11. Drop "Prof." from byline
12. Move AI Disclosure to Acknowledgements (subsection)
13. Clarify n=12 in abstract
14. Add IRB reference
15. Retitle if time permits

---

## RISK ASSESSMENT

**If submitted as-is:**
- 🚨 Desk rejection probability: ~60% (fabricated references will be caught)
- 🚨 Misconduct finding risk: HIGH (fabricated references + incomplete AI disclosure = IEEE integrity violation)
- ✅ Technical merit: GOOD (token-constraint finding is valid)

**After blocking fixes:**
- ✅ Desk rejection risk: <5%
- ✅ Misconduct risk: CLEARED (honest disclosure + real citations)
- ✅ Review probability: ~80%

---

## TIME ESTIMATE

- References [3/4/5]: 20 min (find + verify + format)
- AI Disclosure: 10 min
- Figure reference: 5 min
- p¡0.001: 2 min
- 94% verification: 10 min (check source data)
- Truncated notes reword: 10 min
- Other substantive issues: 20 min

**Total: ~80 minutes**

**Deadline buffer: ~4 hours** (reasonable)

---

## DECISION FRAMEWORK

- **Issue 1-6 (Blocking):** FIX ALL — non-negotiable for ethical submission
- **Issue 7-12 (Substantive):** FIX ALL if time — these will hurt review scores significantly
- **Issue 13-18 (Editorial):** FIX IF TIME — cosmetic, lower impact

**Current recommendation:** Focus on blocking + substantive issues; defer purely editorial ones if deadline pressure rises.
