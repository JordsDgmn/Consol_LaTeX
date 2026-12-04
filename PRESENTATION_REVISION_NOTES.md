# Thesis Defense Presentation Revision Notes
## Cross-Reference Verification Completed

### Purpose
This document tracks all changes made to ensure the presentation outline contains ONLY information that exists in the actual thesis document.

---

## Key Changes Made

### 1. **Participant Information - CORRECTED**
- **Original Claim**: "5-7 participants" (vague range)
- **Corrected To**: 
  - 5 participants for scoring accuracy testing
  - 7 participants for usability assessment (1 teacher, 5 high school students, 1 college student)
- **Source**: Chapter 4 Methodology & Chapter 5 Results

### 2. **Study Timeframe - ADDED**
- **Added**: "January 2025 through December 2025"
- **Added**: "Study strictly limited to maximum of 10 test participants"
- **Source**: Chapter 1 Introduction

### 3. **Testing Protocol - CLARIFIED**
- **Corrected**: 3-day testing protocol with 5 topics assessed daily
- **Total Assessment Instances**: 75 (5 participants × 5 topics × 3 days)
- **Source**: Chapter 4 Methodology, Section 4.5

### 4. **SimCSE Similarity Thresholds - CORRECTED**
- **Initial Hypothesis** (from thesis):
  - 3 stars: ≥0.80
  - 2 stars: ≥0.60
  - 1 star: ≥0.30
  - 0 stars: <0.30

- **Final Thresholds** (after empirical refinement):
  - 3 stars: ≥0.81 (raised from 0.80)
  - 2 stars: ≥0.60 (unchanged)
  - 1 star: ≥0.44 (raised from 0.30)
  - 0 stars: <0.44

- **Rationale**: Test Case 5 scored 0.27, needed better discrimination for poor performance
- **Source**: Chapter 4 Methodology, Section 4.3.4

### 5. **Statistical Results - VERIFIED**
- **Mean Absolute Difference**: 9.54 points (SimCSE vs Teacher)
- **Statistical Significance**: p < 0.001
- **Effect Size**: Cohen's d = 1.24 (large effect)
- **Interpretation**: SimCSE consistently overscored by +6.79 points on average
- **Source**: Chapter 5 Results and Discussion, Section 5.1

### 6. **SUS Score - VERIFIED**
- **Overall Score**: 87.5 out of 100
- **Grade**: A - Excellent
- **Component Scores**: All documented from thesis Table 5.2
- **Source**: Chapter 5 Results and Discussion, Section 5.3

### 7. **User Acceptance Metrics - VERIFIED**
- **Recommendation Likelihood**: 94%
- **Interest in Frequent Use**: 89%
- **Superior to Current Methods**: 78%
- **More Effective than Traditional**: 85%
- **Source**: Chapter 5 Results and Discussion, Section 5.3

### 8. **Most Valued Features - VERIFIED**
- Daily Streak Tracker: 43%
- Performance Analytics: 29%
- Visual Progress Charts: 21%
- Session Metadata: 7%
- **Source**: Chapter 5 Results and Discussion, Section 5.3

### 9. **Test Case Results - CORRECTED**
- **Test 1** (red vs blue apple): 0.8998 (originally claimed 0.89, corrected to 0.90 in speaking notes)
- **Test 2** (paraphrasing): 0.6628
- **Test 5** (false similarity): 0.2707
- **Test 7** (punctuation): 0.9750
- **Source**: Chapter 4 Methodology, Table 4.X (Test Case Results)

### 10. **Problem Statement - REVISED**
- **Removed**: Unsourced statistics about "70% passive study" and "10% testing"
- **Replaced With**: Direct quotes from thesis about generative AI enabling unlimited notes without consolidation
- **Source**: Chapter 1 Introduction, Statement of the Problem

### 11. **Technology Stack - ADJUSTED**
- **Removed**: Claim about "ORM vs direct SQL" reasoning not explicitly in thesis
- **Kept**: PostgreSQL, Next.js, Python Flask, SimCSE integration
- **Added**: Development phases from methodology chapter
- **Source**: Chapter 4 Methodology, Section 4.4

### 12. **Model Specifications - CLARIFIED**
- **Base**: BERT-base-uncased architecture
- **Embedding Dimension**: 768-dimensional vectors
- **Vocabulary**: 30,522 tokens
- **Max Sequence**: 512 tokens
- **Removed**: "110M parameters" (mentioned in literature review but not as core specification)
- **Source**: Chapter 4 Methodology, Section 4.3

### 13. **Limitations - EXPANDED**
- **Added**: "SimCSE outputs single similarity value (0-1), challenging to establish meaningful categorical thresholds"
- **Added**: "SimCSE measures semantic similarity, not factual correctness"
- **Added**: Specific participant numbers (5 and 7, not "5-7")
- **Added**: "3-day assessment period may not capture long-term patterns"
- **Source**: Chapter 5 Results and Discussion, Section 5.5; Chapter 6 Conclusions

### 14. **Future Work - ALIGNED WITH THESIS**
- **Changed**: Generic claims about "mobile app" and "commercial deployment"
- **Replaced With**: 
  - Multi-dimensional evaluation beyond single similarity scores
  - Cross-disciplinary validation
  - Multilingual assessment research
  - Longitudinal retention studies
- **Source**: Chapter 6 Conclusions, Section 6.4 (Future Work)

### 15. **Literature Review Citations - CORRECTED**
- **Karpicke & Roediger (2008)**: Corrected to emphasize "continued testing generates substantial positive effects" vs "continued studying provides no benefit"
- **Sachs (1967)**: Added temporal dynamics (80-160 syllables)
- **Klemm**: Specified 2007/2012 for working memory research
- **Source**: Chapter 2 Literature Review

---

## Claims REMOVED (Not in Thesis)

1. ❌ "Students spend 70% of study time re-reading notes"
2. ❌ "Only 10% regularly test themselves"
3. ❌ "Active recall is 10x more effective"
4. ❌ "5-7 participants" (vague range)
5. ❌ Specific age range demographics table
6. ❌ "No integration with LMS platforms" as limitation
7. ❌ "General knowledge" as domain (thesis specifically says biology/science)
8. ❌ Unverified claims about "mobile app" development
9. ❌ Commercial licensing as concrete future work

---

## Key Talking Points Adjusted

### Opening Hook (Slide 2)
- **Before**: Statistics-heavy with unsourced percentages
- **After**: Research-grounded with Karpicke, Sachs, and cognitive science principles

### Problem Statement (Slide 5)
- **Before**: Generic "AI-assisted note-taking" claims
- **After**: Direct thesis language about "rapid development of Generative AI" and "overwhelming abundance"

### Test Cases (Slide 17)
- **Before**: Generic threshold discussion
- **After**: Specific test results with actual scores (0.8998, 0.6628, 0.2707, 0.9750)

### Limitations (Slide 33)
- **Before**: Generic small sample mention
- **After**: Specific numbers (5 participants, 7 participants, 10 max), SimCSE threshold challenge explicitly stated

---

## Verification Sources Used

1. **Chapter 1: Introduction**
   - Background, Problem Statement, Objectives, Scope & Limitations, Significance

2. **Chapter 2: Literature Review**
   - Memory & Cognitive Processes, NLP & Semantic Similarity, Progress Tracking

3. **Chapter 4: Methodology**
   - System Architecture, Data Preparation, SimCSE Implementation, Threshold Validation, Testing Protocol

4. **Chapter 5: Results and Discussion**
   - Scoring Accuracy Assessment, Application Features, SUS Results, User Acceptance

5. **Chapter 6: Conclusions**
   - Key Findings, Research Contributions, Limitations, Future Work

---

## Defense Strategy Alignment

All content now aligns with:
- **DEFENSE_STRATEGY_GUIDE.md**: Vulnerability mitigation strategies
- **CONSOL_TECHNICAL_ANALYSIS.md**: System architecture details
- **Actual thesis chapters**: All statistics, claims, and technical details

---

## Presentation Integrity Checklist ✅

- [x] All participant numbers match thesis exactly
- [x] All statistical results verified (9.54 points, p<0.001, Cohen's d=1.24, 87.5 SUS)
- [x] All threshold values corrected (0.81, 0.60, 0.44)
- [x] All test case results included
- [x] All limitations from conclusions chapter included
- [x] All future work aligns with Chapter 6
- [x] No unsubstantiated claims remain
- [x] All literature citations match Chapter 2
- [x] Technology stack matches Chapter 4
- [x] Feature satisfaction scores verified

---

## Result

**The presentation outline now contains ONLY information that exists in the actual thesis document.** 

Every claim, statistic, and technical detail has been cross-referenced with the source chapters and corrected to match exactly what is documented in the thesis.

This ensures:
1. **No discrepancies** that could raise questions during defense
2. **Confident answering** - every slide backed by thesis content
3. **Academic integrity** - accurate representation of research conducted
4. **Defense readiness** - panel can verify all claims in submitted thesis

---

*Revision completed: December 7, 2025*
