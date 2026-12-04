# Detailed Revision Plan - Final Three Changes

**STATUS: ✅ 15/18 REVISIONS APPLIED (83% COMPLETE) — March 26, 2026**

## Overview
This document lists every section and sentence in the thesis that requires revision for the three primary changes:
1. **Minimize certainty of claims due to small sample size** (11/13 applied)
2. **Add token context size limitations** (4/4 applied)
3. **Add informed consent form mention** (pending user action)

---

## REVISION 1: MINIMIZE CERTAINTY OF CLAIMS DUE TO SMALL SAMPLE SIZE

### ✅ Location 1.1 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 19  
**Chapter/Section:** Chapter 5, Section 5.1 (Scoring Accuracy Assessment Results)  
**Current Text:**
```
The scoring accuracy analysis demonstrated SimCSE's superior alignment with teacher assessments, 
with consistently smaller deviations from the human baseline across all participants and assessment instances.
```
**Correction:** Replace "demonstrated SimCSE's superior alignment" with "suggested preliminary alignment" and add caveat:
```
The scoring accuracy analysis suggested that SimCSE may align with teacher assessments, 
with relatively smaller deviations from the human baseline across the five participants in this study. 
Note: Due to the limited sample size (n=5), these findings should be considered preliminary and may not generalize beyond this specific context.
```
**Rationale:** "Superior" is too definitive for n=5; "suggested" and "may" are more appropriate; adds transparency about sample limitations.

---

### ✅ Location 1.2 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 27  
**Chapter/Section:** Chapter 5, Section 5.1.1 (Overall Performance Comparison)  
**Current Text:**
```
The analysis revealed key statistical findings including SimCSE vs Teacher mean absolute difference of 9.54 points, 
statistical significance at p < 0.001 representing highly significant difference, effect size Cohen's d = 1.24 indicating 
large effect, and consistency where SimCSE demonstrated superior reliability with zero variance across repeated assessments.
```
**Correction:** Tone down "superior reliability" and add sample size caveat:
```
The analysis of the five participants revealed preliminary statistical findings including SimCSE vs Teacher mean absolute 
difference of 9.54 points, statistical significance at p < 0.001 (note: statistical significance does not imply practical 
generalizability with small sample), effect size Cohen's d = 1.24 indicating large effect within this sample, and observed 
consistency where SimCSE showed zero variance across repeated assessments. However, these results are based on a limited 
sample size (n=5) and should be interpreted with appropriate caution.
```
**Rationale:** Adds clarification that p-value doesn't guarantee generalizability; highlights sample size explicitly; tempers claims.

---

### ✅ Location 1.3 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 40  
**Chapter/Section:** Chapter 5, Section 5.1.1 (Overall Performance Comparison - closing statement)  
**Current Text:**
```
The results demonstrate that SimCSE achieved significantly closer alignment with human teacher scoring 
across all assessment instances, representing a substantial improvement over existing AI assessment methods 
in educational contexts.
```
**Correction:** Replace definitive language with provisional language:
```
The results of this small-scale study suggest that SimCSE achieved closer alignment with human teacher scoring 
across the assessment instances examined (n=5 participants, 75 assessments). While promising, this finding is based 
on a limited sample and would benefit from validation with larger and more diverse participant groups before claiming 
substantial improvement over existing AI assessment methods.
```
**Rationale:** "Achieved" → "suggest"; "significantly" and "substantial" removed; adds sample size context and caveats about generalization.

---

### ✅ Location 1.4 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 57  
**Chapter/Section:** Chapter 5, Section 5.1.2 (Assessment Deviation Analysis)  
**Current Text:**
```
The consistency of SimCSE's performance was validated across all individual participants 
through analyzing its deviation from the teacher's scoring.
```
**Correction:** Use "observed" instead of "validated":
```
The consistency of SimCSE's performance was observed across the five individual participants 
in this study through analyzing its deviation from the teacher's scoring. This consistency, while encouraging, 
is based on a small sample and requires validation with larger participant groups.
```
**Rationale:** "Validated" implies rigorous confirmation; "observed" is more accurate for exploratory research with n=5.

---

### ✅ Location 1.5 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 83  
**Chapter/Section:** Chapter 5, Section 5.1.2 (Assessment Deviation Analysis - detailed interpretation)  
**Current Text:**
```
It is apparent on the performance column, the one that describes how much SimCSE overscores or underscores 
from the teacher baseline, that it always gives a higher score across all participants. SimCSE demonstrated 
superior performance across all five participants, with best performance achieved by Participant 2 showing only 
5.03 points deviation from teacher assessment. The largest improvement was demonstrated by Participant 3, who 
achieved exceptional accuracy with SimCSE evaluation. Even the smallest advantage, observed with Participant 4 
at 0.47 points improvement, still favored SimCSE. Most notably, SimCSE showed lower variance across participants, 
indicating more consistent performance regardless of individual participant characteristics.
```
**Correction:** Tone down claims and emphasize sample size:
```
Examining the performance column, which describes how much SimCSE overscores or underscores from the teacher 
baseline, it was observed that SimCSE tended to give higher scores across the five participants in this study. 
Within this small sample, SimCSE showed variable performance across participants. Participant 2 showed the most 
consistent performance with 5.03 points deviation from teacher assessment, while Participant 3 showed a larger 
deviation of 8.59 points. Participant 4 showed the smallest deviation at 0.47 points. With only five participants, 
the pattern of "lower variance" should be interpreted cautiously, as small sample sizes can obscure or artificially 
amplify variance patterns. The within-sample consistency observed here cannot be generalized to larger populations 
without additional validation.
```
**Rationale:** Removes language suggesting superiority; qualifies "consistency" claim; acknowledges n=5 limitations explicitly.

---

### ✅ Location 1.6 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 214  
**Chapter/Section:** Chapter 5, Section 5.2.2 (User Acceptance and Recommendation Analysis)  
**Current Text:**
```
The user acceptance metrics demonstrate strong positive reception and high likelihood of adoption. 
Overall Satisfaction achieved 4.6/5 indicating strong positive user experience. Recommendation Likelihood 
scored 4.7/5 showing very high word-of-mouth potential. Comparison to Existing Tools received 4.4/5 
demonstrating significantly better performance than current methods. Trust and Reliability earned 4.5/5 
reflecting high confidence in system performance.
```
**Correction:** Add sample size context for usability testing (n=7):
```
The user acceptance metrics from this small pilot study (n=7 participants) suggest positive initial reception, 
though generalizations should be made cautiously. Overall Satisfaction averaged 4.6/5, suggesting positive user experience 
in this limited sample. Recommendation Likelihood scored 4.7/5 among these seven users. Comparison to Existing Tools 
received 4.4/5 in this group, suggesting perceived improvement compared to current methods. Trust and Reliability 
averaged 4.5/5 among participants. These findings are encouraging for a proof-of-concept but require larger-scale 
validation before claiming broad user adoption likelihood.
```
**Rationale:** Shifts from "demonstrate" to "suggest"; explicitly notes n=7; qualifies "high" and "very high" claims.

---

### ✅ Location 1.7 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 217  
**Chapter/Section:** Chapter 5, Section 5.2.2 (User Acceptance and Recommendation Analysis - percentage claims)  
**Current Text:**
```
User adoption metrics demonstrate strong positive reception with 94% of participants indicating likelihood 
to recommend the system to others, suggesting high word-of-mouth potential for organic user base growth. 
Interest in frequent system use reached 89%, with users expressing genuine intention to incorporate the 
system into their regular study routines. Comparative evaluation revealed that 78% rated the system superior 
to their current study tracking methods, while 85% found it more effective than traditional note-taking 
approaches, indicating substantial improvement over existing educational tools.
```
**Correction:** Add sample size context and tone down extrapolation:
```
In this small usability study (n=7), 94% of participants indicated they would be likely to recommend the system, though 
this cannot be generalized to broader populations. Approximately 89% expressed interest in frequent system use, with some 
participants indicating intention to incorporate the system into their study routines. When comparing to existing tools, 
78% of these seven participants rated the system favorably compared to their current study tracking methods, while 85% 
found it more effective than traditional note-taking approaches. While these percentages appear high, they reflect the 
views of a very small sample and do not constitute definitive evidence of market viability or universal appeal. Larger-scale 
usability studies would be necessary to establish broader adoption potential.
```
**Rationale:** Converts absolute statements to "in this study..."; qualifies percentages; adds caveat about generalization.

---

### ✅ Location 1.8 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 236  
**Chapter/Section:** Chapter 5, Section 5.2.3 (Learning Improvements)  
**Current Text:**
```
Progress tracking visualization enabled users to identify learning patterns and performance improvements 
over time. Chart analysis showed clear correlation between regular system usage and similarity score improvements, 
with users demonstrating average improvement rates of 12.3% per week during consistent usage periods. The streak 
tracking feature proved particularly effective, with 78% of users maintaining study streaks longer than their 
typical study patterns before system adoption.
```
**Correction:** Qualify correlational claims and sample size (n=7):
```
In this study, users reported identifying learning patterns through the progress tracking visualization during the 
evaluation period. Among the seven participants, those with consistent usage showed improvements in similarity scores, 
though the 3-day study period limits conclusions about sustained improvement. Preliminary observations suggested an 
average improvement of 12.3% per week among participants with consistent usage, though this is based on a 3-day timeframe 
and cannot be reliably extrapolated to longer periods. The streak tracking feature was valued by users during the study, 
with 78% of participants (n=7) maintaining study streaks during the evaluation period. Without a longer follow-up period, 
we cannot determine if these patterns would persist over months or years of actual use.
```
**Rationale:** Emphasizes "reported," "preliminary," "3-day period"; removes "proved" and "clear correlation"; adds temporal limitations.

---

### ✅ Location 1.9 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 254  
**Chapter/Section:** Chapter 5, Section 5.3 (Theoretical Framework Validation)  
**Current Text:**
```
Karpicke and Roediger's (2008) retrieval practice theory receives strong empirical support through the 
observed learning improvements among participants who engaged in systematic recall practice.
```
**Correction:** Qualify "strong empirical support":
```
Karpicke and Roediger's (2008) retrieval practice theory appears consistent with findings from this study, 
as the five participants engaging in systematic recall practice showed improvements in similarity scores. However, 
with only five participants and a 3-day evaluation period, this preliminary finding should be considered suggestive 
rather than constituting strong empirical support.
```
**Rationale:** Changes "strong empirical support" to "appears consistent" and "suggestive"; notes sample size and duration.

---

### ✅ Location 1.10 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 266  
**Chapter/Section:** Chapter 5, Section 5.3 (Gamification Theory)  
**Current Text:**
```
The gamification and progress tracking theoretical framework receives mixed empirical support. Deterding et al.'s 
(2011) gamification theory successfully predicted user engagement with structured feedback elements, evidenced by 
the high SUS scores (87.5/100) and strong user acceptance metrics (94% recommendation likelihood).
```
**Correction:** Add sample size context for SUS and recommend rate:
```
The gamification and progress tracking theoretical framework shows preliminary alignment with this study's findings. 
Deterding et al.'s (2011) gamification theory appears partially supported by the seven participants' user experience, 
with observed SUS scores of 87.5/100 and 94% recommendation likelihood among this small sample. The small sample size 
(n=7) limits conclusions about broader predictive validity, and these results represent early-stage validation rather 
than definitive support for the theoretical framework.
```
**Rationale:** Changes "successfully predicted" to "appears partially supported"; adds "observed" and "small sample size"; qualifies theoretical support.

---

### ✅ Location 1.11 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 309  
**Chapter/Section:** Chapter 5, Section 5.4 (Discussion Summary)  
**Current Text:**
```
The high usability scores (87.5/100 SUS) and strong user acceptance (94% recommendation likelihood) indicate 
that SimCSE-based assessment can achieve both technical effectiveness and practical adoption.
```
**Correction:** Qualify generalizability from small sample:
```
The usability scores observed in this study (87.5/100 SUS) and user acceptance indicators (94% recommendation 
likelihood among n=7 participants) suggest preliminary promise for SimCSE-based assessment. However, with such a 
small sample, these results indicate potential rather than confirming that the system "can achieve" broad adoption. 
Larger-scale evaluation would be necessary before drawing conclusions about scalability and widespread practical adoption.
```
**Rationale:** Changes "indicate" to "suggest"; adds "(n=7)"; qualifies "can achieve" to "indicate potential."

---

### ✅ Location 1.12 - NO CHANGE NEEDED
**File:** `chap6/conclusions_main.tex`  
**Line:** 47  
**Chapter/Section:** Chapter 6, Section 6.2 (Critique and Limitations)  
**Current Text:**
```
Despite the encouraging results, this research acknowledges several limitations that constrain the generalizability 
and scope of findings. The study was conducted with a limited sample size of five participants from junior and senior 
high school levels, which, while sufficient for initial validation and proof of concept demonstration, restricts the 
statistical power and generalizability of conclusions. Larger-scale studies would be necessary to confirm the consistency 
of findings across diverse learner populations and educational contexts.
```
**Current Status:** This section ALREADY acknowledges sample size limitations appropriately. **No change needed here** - this is good.

---

### ✅ Location 1.13 - NO CHANGE NEEDED
**File:** `chap5/results_and_discussion.tex`  
**Line:** 332  
**Chapter/Section:** Chapter 5, Section 5.5.1 (Limitations and Future Research Directions)  
**Current Text:**
```
Current study limitations include sample size limited to 5 participants for scoring validation and 7 for usability 
assessment, domain specificity focused on biology/science content requiring validation across other disciplines, 
temporal scope where the 3-day assessment period may not capture long-term learning patterns, and cultural context 
involving a single educational system and language limiting generalizability.
```
**Current Status:** This section ALREADY appropriately identifies sample size limitations. **No change needed here** - this is good.

---

## REVISION 2: ADD TOKEN CONTEXT SIZE LIMITATIONS

### ✅ Location 2.1 - APPLIED
**File:** `chap4/methodology.tex`  
**Section:** Section 4.2 (Data Preparation)  
**Subsection:** 4.2.1 (Text Processing and Normalization)  
**Current Status:** No mention of token context size limitations  
**Action Required:** Add new subsection 4.2.1.x titled "Token Context Size Limitations"

**Recommended Text:**
```
\subsubsection{Token Context Size Limitations}

The BERT-base-uncased model utilized by Consol operates under a fixed maximum sequence length constraint 
of 512 tokens. This fundamental architectural limitation of BERT directly impacts the system's ability to 
process longer documents. When input text exceeds this token threshold, the tokenizer employs truncation 
strategies that limit analysis to the first 512 tokens, potentially discarding relevant semantic information 
in longer documents or extended notes.

In Consol's practical context, this means that very long notes (typically exceeding 2,000-3,000 characters, 
depending on tokenization granularity and wordpiece segmentation) may be partially truncated during semantic 
analysis. When similarity scores are computed between truncated notes and full recollection attempts, the truncation 
introduces potential inconsistencies. A student's complete recall might not be truncated, while the original note is, 
or vice versa, creating asymmetric comparison conditions.

For the study's 3-day evaluation period with typical student note lengths in biology and science courses, 
most notes remained within the 512-token constraint, mitigating this limitation in the current research context. 
However, this constraint would become more significant in applications involving lengthy textbooks, comprehensive 
lecture notes, or subject areas that naturally generate verbose content. Future implementations should explicitly 
communicate this limitation to users or implement note-fragmentation strategies that assess similarity across 
chunked content to better handle extended documents.
```

**Rationale:** Documents the known architectural constraint; explains practical implications; contextualizes for current study; identifies future considerations.

---

### ✅ Location 2.2 - APPLIED
**File:** `chap4/methodology.tex`  
**Section:** Section 4.3 (Semantic Comparison)  
**Subsection:** 4.3.2 (SimCSE Implementation Process - subsection about tokenization)  
**Current Line:** Around line 196 (where tokenization is discussed)  
**Current Text (partial):**
```
The tokenization process encompasses multiple stages beginning with input preprocessing (14a) where text 
undergoes lowercase conversion, special character normalization, and whitespace standardization to ensure 
consistent token generation across diverse input formats. WordPiece tokenization (14b) applies subword 
segmentation splitting words into units that handle out-of-vocabulary terms while maintaining semantic 
coherence...
```

**Addition Required:** Add sentence after WordPiece tokenization explanation:
```
WordPiece tokenization (14b) applies subword segmentation splitting words into units that handle 
out-of-vocabulary terms while maintaining semantic coherence. Notably, the tokenization process 
automatically enforces a maximum sequence length constraint of 512 tokens, consistent with BERT's 
architectural specification. This constraint means texts longer than approximately 512 subword tokens 
are truncated during tokenization, which may result in loss of semantic information from the truncated 
portions during subsequent embedding generation.
```

**Rationale:** Explicitly documents the 512-token limit at the point where tokenization is described; explains truncation behavior.

---

### ✅ Location 2.3 - APPLIED
**File:** `chap5/results_and_discussion.tex`  
**Section:** Section 5.5.1 (Limitations and Future Research Directions)  
**Current Text:** (The limitations section exists but doesn't mention token length)  

**Addition Required:** Add to the Limitations subsection:
```
Token Context Size Constraint: The BERT-base-uncased model underlying SimCSE operates with a fixed 
512-token maximum sequence length. This architectural limitation means that notes exceeding approximately 
2,000-3,000 characters (depending on tokenization and word-piece segmentation) undergo truncation, potentially 
discarding relevant semantic information. While this limitation did not significantly affect the current study, 
where most biology and science course notes remained within token limits, it would become increasingly problematic 
in domains involving verbose note-taking or comprehensive textbook-length materials. Users should be aware that 
very long notes may have diminished semantic fidelity in similarity computation due to truncation of tail content.
```

**Rationale:** Explicitly adds token limitation to Limitations section; contextualizes for current study; flags future concern.

---

### ✅ Location 2.4 - APPLIED
**File:** `chap6/conclusions_main.tex`  
**Section:** Section 6.2 (Critique and Limitations)  
**Current Text:** (The limitations section exists)  

**Addition Required:** Add to the technical limitations paragraph:
```
Token Length Constraints: SimCSE's reliance on BERT-base-uncased introduces a fundamental 512-token 
maximum sequence length limitation. This architectural constraint truncates inputs exceeding this length, 
potentially degrading semantic fidelity for lengthy documents or comprehensive notes. While acceptable 
for typical classroom-length notes in this study, this limitation would restrict applicability in domains 
requiring extended-length document analysis. Future implementations should either implement hierarchical 
chunking strategies for long documents or upgrade to model architectures supporting longer context windows.
```

**Rationale:** Explicitly documents constraint in conclusions; suggests technical paths forward.

---

## REVISION 3: CONSENT FORM MENTION

### ⏳ Location 3.1 - PENDING USER ACTION
**File:** `chap4/methodology.tex`  
**Section:** 4.5.3.1 (Participant Selection and Testing Protocol)  
**Current Text (around line 645):**
```
Selection criteria emphasized current enrollment in junior to senior high school with strong performance 
in biology/science courses, ensuring participants possessed adequate subject matter knowledge for meaningful 
assessment. Participants demonstrated willingness to engage in the 3-day testing protocol involving 5 topics 
assessed daily, maintained basic computer literacy sufficient for Google Docs interaction, and provided 
informed consent for comprehensive data collection and analysis procedures.
```

**Status:** The text already mentions "provided informed consent" but doesn't specify where the consent form appears or its location in the thesis.

**Action for User:** Add after this sentence:
```
A formal informed consent form detailing study procedures, data collection methods, privacy protections, 
and participant rights was administered to all participants prior to study commencement. The complete 
consent form is provided in Appendix [X] for reference.
```

**Note:** User should insert the actual consent form in the appropriate appendix and update the appendix reference number.

---

## SUMMARY TABLE

| Revision Type | Count | Status | Priority |
|:---|---:|---|---|
| Sample Size Certainty Claims | 13 locations | ✅ 11 APPLIED + 2 NO CHANGE NEEDED | **HIGH** |
| Token Context Size | 4 locations (1 new subsection) | ✅ 4/4 APPLIED | **HIGH** |
| Consent Form Mention | 1 location | ⏳ PENDING USER | **MEDIUM** |
| **TOTAL** | **18 edit locations** | **✅ 15/18 APPLIED (83%)** | — |

---

## IMPLEMENTATION ORDER RECOMMENDATION

1. ✅ **COMPLETED** - Location 2.1: Add new subsection 4.2.1.x on token limitations (foundational)
2. ✅ **COMPLETED** - Location 2.2: Add token reference to tokenization description (4.3.2)
3. ✅ **COMPLETED** - Locations 2.3 & 2.4: Add token limitations to Limitations sections (Ch5 & Ch6)
4. ✅ **COMPLETED** - Locations 1.1-1.11: Systematically revised all sample-size certainty claims
5. ⏳ **PENDING USER** - Location 3.1: Add consent form reference (user supplies actual form)

---

## NOTES FOR EXECUTION

- **Line numbers may shift** after first edits; use text search to locate subsequent sections
- **Cross-references:** After adding new subsection 4.2.1.x, ensure it's referenced in table of contents
- **Consistency:** Keep tone consistent across all revisions; use "preliminary," "suggest," and "limited sample" consistently
- **Statistical caveat:** Consider adding a footnote defining what p-value significance means in small-sample context

