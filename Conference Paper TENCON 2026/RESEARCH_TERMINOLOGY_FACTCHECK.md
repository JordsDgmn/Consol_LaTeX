# Research Terminology & Fact-Check Reference

**Date:** May 19, 2026  
**Purpose:** Clarify research terminology and technical facts for TENCON 2026 paper

---

## Q1: Is BERT-base Strictly Limited to 512 Token Max?

**Answer:** ✅ **YES — This is accurate.**

**Technical Details:**
- BERT-base-uncased has **maximum sequence length of 512 tokens**
- This is a hard architectural limit built into the model
- Root cause: BERT was pre-trained with this limit due to computational constraints (attention mechanism is O(n²) complexity)
- During fine-tuning or inference, you **cannot input longer sequences** without truncation or modification
- Alternative models address this:
  - **Longformer** (2020): Up to 4,096 tokens
  - **RoBERTa-long**: 1,024 tokens
  - **ELECTRA-base**: 512 tokens (same as BERT)

**Fact Status in Paper:** ✅ VERIFIED — The 512-token constraint statement is factually correct.

---

## Q2: "Proposed Mitigation Strategies" — Implemented or Not?

**Current Status:** ❌ **NOT IMPLEMENTED**

**What the abstract currently says:**
> "We propose three mitigation strategies: hierarchical section-level scoring, alternative models supporting longer sequences (Longformer), and user guidance for note conciseness."

**Problem:** 
- This implies you tested/implemented these strategies
- In reality, these are suggestions for *future work*, not things you did in this pilot

**Solution Options:**

**Option A (Recommend):** Rephrase as future work / suggestions
```latex
"Future work could explore mitigation strategies including hierarchical section-level scoring, 
alternative models supporting longer sequences (e.g., Longformer), and user guidance for 
note conciseness. These approaches warrant investigation as next steps in system development."
```

**Option B:** Remove entirely and just state the finding
```latex
"Token constraints represent a critical consideration for future deployment and system design 
improvements."
```

**Recommendation:** Use **Option A** — it acknowledges potential solutions without claiming you implemented them.

---

## Q3: What Does "Pilot" Study Mean?

**Definition:**
A **pilot study** is a small-scale, preliminary study designed to:
1. Test the feasibility of research methods
2. Identify potential problems with procedures
3. Gather preliminary data and effect size estimates
4. Guide design of larger, definitive studies

**Key Characteristics:**
- Small sample size (n < 30, often n=5-10)
- Short duration (days/weeks, not months/years)
- Limited scope (one setting, one population, specific focus)
- Goal is NOT to generalize findings, but to validate approach

**Your Study Fits "Pilot" Because:**
- ✅ Small samples (n=5 for accuracy, n=7 for usability)
- ✅ Short duration (3-day protocol)
- ✅ Single platform (Consol only)
- ✅ Specific population (high school students + diverse professionals)
- ✅ Goal: Feasibility evaluation, not generalizable results
- ✅ Proper frame: "Observed effect size (d=1.24) suggests n=35 needed for confirmatory studies"

**Is "Pilot" the best term?** 
- **YES** — this is the standard research terminology
- Alternative terms: "feasibility study," "preliminary study," "proof-of-concept"
- "Pilot" is most widely recognized in academic literature

**Usage in Your Paper:**
- ✅ "This pilot study is the first to quantify..." (appropriate)
- ✅ "These pilot findings demonstrate..." (appropriate)
- ✅ "These are intentional pilot findings within a feasibility phase" (appropriate)

---

## Summary for Future Reference

| Term/Fact | Status | Use in Paper? |
|-----------|--------|---------------|
| BERT 512-token limit | ✅ Verified fact | Use confidently |
| Proposed mitigation strategies | ❌ Not implemented | REPHRASE as future work |
| "Pilot study" terminology | ✅ Correct usage | Continue using |

---

## Recommended Action (Before Submission)

**Abstract Fix for Mitigation Strategies:**

**Current (problematic):**
```
"We propose three mitigation strategies: hierarchical section-level scoring, 
alternative models supporting longer sequences (Longformer), and user guidance 
for note conciseness."
```

**Revised (accurate):**
```
"Future work could explore mitigation strategies including hierarchical section-level 
scoring, alternative models supporting longer sequences (Longformer), and user guidance 
for note conciseness. These approaches warrant investigation as next steps toward 
production-ready deployment."
```

This maintains the constructive findings without implying unimplemented work.

