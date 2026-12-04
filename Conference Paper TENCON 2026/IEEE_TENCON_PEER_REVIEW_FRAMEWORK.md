# IEEE TENCON 2026 Conference Paper Review Framework
## Comprehensive AI-Powered Peer Review Evaluation Rubric

**Purpose:** Provide rigorous, non-lenient evaluation criteria matching IEEE Region 10 Conference (TENCON) 2026 peer review standards. This document enables blind, unbiased assessment of conference paper submissions.

**Document Version:** 1.0  
**Created:** May 15, 2026  
**Applicable Venue:** TENCON 2026 (October 10-13, 2026, Bali, Indonesia)  
**Submission Format:** IEEE IEEEtran class, 5-page limit, single-column

---

## SECTION A: ADMINISTRATIVE COMPLIANCE

### A1. Format & Length Requirements
**Maximum Score: 10 points** | **Pass/Fail Requirement**

#### Evaluation Criteria (BINARY: PASS/FAIL)

- [ ] **Page Count:** Exactly 3-5 pages (IEEE conference standard)
  - Automated check: Word count 2000-3500 words typical
  - Penalty if <3 or >5: **AUTOMATIC DESK REJECTION**
  - **Assessment:** Count total pages in PDF output

- [ ] **Document Class:** IEEEtran.cls v1.8 or compatible
  - Check: PDF metadata, header formatting
  - Penalty if non-IEEE format: **AUTOMATIC DESK REJECTION**

- [ ] **Margins:** 0.75 inches (1.9 cm) all sides
  - Penalty if excessive margins used to compress content: Flag as poor faith submission
  - Assessment: Visual inspection of page layout

- [ ] **Font Size:** 10pt main body text minimum
  - Penalty if <10pt to force more content: **REJECTION FLAG**
  - Assessment: Visual check

- [ ] **No Placeholders:** Zero instances of:
  - `[PLACEHOLDER]`, `[TODO]`, `[CITATION NEEDED]`, `[INSERT]`
  - Square brackets in captions unless part of formal notation
  - Unfilled figure descriptions
  - **Finding any placeholder:** **AUTOMATIC REJECTION**
  - Assessment: Full-text search for bracket patterns

**Review Instruction:** If ANY of above fail, the paper is not submission-ready. Flag as **REJECT - ADMINISTRATIVE NON-COMPLIANCE** and cease further review.

---

### A2. Similarity/Plagiarism Compliance
**Maximum Score: 5 points** | **Pass/Fail Requirement**

#### Evaluation Criteria

- [ ] **Similarity Index:** <30% on plagiarism detection tool (Turnitin, iThenticate, Similarity)
  - >30%: **AUTOMATIC REJECTION** per TENCON guidelines
  - Assessment: This review assumes plagiarism check already passed; if not available, note as **RISK: UNVERIFIED**

- [ ] **Self-Plagiarism:** No more than 15% verbatim from prior publications
  - Flag if author appears to be recycling own papers without clear citation
  - Assessment: Compare against author's prior work if traceable

- [ ] **Citation Integrity:** All claims attributed; no citation padding
  - Citation padding: Citing 15+ references for simple 5-page paper
  - Assessment: Spot-check references against claims made

**Review Instruction:** If similarity >30%, issue **REJECT - PLAGIARISM/SIMILARITY THRESHOLD EXCEEDED**. Stop further review.

---

### A3. Author Information Verification
**Maximum Score: 3 points** | **Info Check**

#### Evaluation Criteria

- [ ] **Single-blind Review Compliance:** Author name and affiliation visible (will be hidden for review phase)
  - Assessment: Confirm name, institution, email present in author block
  
- [ ] **Author Credentials Listed:** Institution/department clearly stated
  - Assessment: Author should have clear affiliation

- [ ] **Contact Information:** Valid email address provided
  - Assessment: Email format appears legitimate (ends in .edu, .org, .gov, .msuiit.edu.ph, etc.)

**Review Instruction:** Note any concerns but do not reject based on author info unless fraudulent/missing entirely. This is administrative only.

---

## SECTION B: TECHNICAL CONTENT EVALUATION

### B1. Research Problem & Motivation
**Maximum Score: 15 points** | **Critical Component**

#### Scoring Rubric (5-point scale per criterion)

**B1a. Problem Clarity (0-5 points)**
- **5 points (Excellent):** Problem is clearly articulated, well-motivated, and directly addressable
  - Reviewer check: Can you summarize the problem in 1-2 sentences without reading twice?
  
- **4 points (Good):** Problem is clear but motivation could be stronger
  - Issue: Limited context on why this problem matters to the field
  
- **3 points (Fair):** Problem statement exists but is somewhat vague or buried
  - Issue: Reader must infer the core problem; not explicitly stated upfront
  
- **2 points (Poor):** Problem is unclear; reader uncertain what is being investigated
  - Issue: Multiple possible interpretations; lacks coherence
  
- **0-1 points (Unacceptable):** No clear problem statement; appears unfocused
  - Issue: Paper reads as exploratory without specific hypothesis

**Assessment Questions:**
- Can you articulate the research problem in <25 words?
- Does the introduction explain WHY this problem matters?
- Is there a clear gap between current state and desired state?
- Does the problem align with TENCON scope (Computing & Computational Intelligence)?

---

**B1b. Related Work & Research Gap (0-5 points)**
- **5 points (Excellent):** Comprehensive literature review; clearly identifies what exists vs. what is missing
  - Related work discusses 5+ relevant prior works
  - Gap is explicitly stated and justifies the current research
  
- **4 points (Good):** Related work is adequate; gap is identifiable but not emphasized
  - Missing 1-2 key references
  - Gap is implicit rather than explicit
  
- **3 points (Fair):** Related work exists but is superficial; gap is vague
  - References seem cherry-picked rather than representative
  - Connection between prior work and current study is unclear
  
- **2 points (Poor):** Related work is minimal; research gap is not justified
  - <3 relevant references
  - No clear explanation of why current work is needed
  
- **0-1 points (Unacceptable):** No related work section or inadequate literature engagement
  - Appears to be written in isolation
  - No awareness of prior research

**Assessment Questions:**
- Are the cited papers actually relevant to this research?
- Does the paper explain what prior work does NOT address?
- Is the novelty of this work clear compared to related efforts?
- Are the references recent (preferably <5 years old for 2026)?

---

**B1c. Research Objectives & Contributions (0-5 points)**
- **5 points (Excellent):** Clear, measurable objectives; contributions are significant and well-articulated
  - 2-3 specific research objectives stated
  - Contributions are concrete (e.g., "We implement X and demonstrate Y")
  
- **4 points (Good):** Objectives are clear; contributions are stated but somewhat incremental
  - Objectives exist but could be more specific
  - Contributions are valid but modest
  
- **3 points (Fair):** Objectives are implicit; contributions are unclear
  - Reader must infer what the study aims to accomplish
  - Contribution claims are vague or overstated
  
- **2 points (Poor):** Objectives are vague; contributions are minimal or unclear
  - Study direction is ambiguous
  - Unclear what new knowledge is generated
  
- **0-1 points (Unacceptable):** No clear objectives; contributions are trivial or missing
  - Study appears to have no defined goals
  - No novel contribution evident

**Assessment Questions:**
- Can you list 2-3 specific objectives of this research?
- What is NEW compared to prior work (not just application of existing methods)?
- Are contributions overstated relative to sample size/scope?
- Do contributions justify the research effort?

---

**B1 OVERALL SUBSECTION SCORE:** Average of B1a + B1b + B1c

**Scoring Guidance:**
- **12-15 points:** Strong problem formulation; ready for technical review
- **9-11 points:** Adequate but could strengthen motivation and novelty
- **6-8 points:** Weak motivation; significant gaps in research justification
- **0-5 points:** Insufficient; fundamental issues with problem framing

---

### B2. Methodology & Study Design
**Maximum Score: 25 points** | **Critical Component**

#### Scoring Rubric (5-point scale per criterion)

**B2a. Technical Approach / System Design (0-5 points)**
- **5 points (Excellent):** Technical approach is sound, well-described, and appropriate for the research question
  - System architecture is clearly explained
  - Technical choices are justified
  - Implementation details sufficient for reproducibility
  
- **4 points (Good):** Approach is generally sound but lacks some detail
  - Architecture is understandable but could be more explicit
  - Some justification for technical decisions
  
- **3 points (Fair):** Approach is reasonable but unclear or inadequately justified
  - Reader must infer some design decisions
  - Limited explanation of why this approach was chosen
  
- **2 points (Poor):** Approach is vague; significant gaps in description
  - Technical details are sparse or scattered
  - Insufficient information to understand or reproduce work
  
- **0-1 points (Unacceptable):** Approach is unclear or inappropriate
  - Technical description is missing or incomprehensible
  - Design choices seem arbitrary or unjustified

**Assessment Questions:**
- Could another researcher implement this system from the description?
- Are the technical tools/models appropriate for the task?
- Are architectural decisions explained and justified?
- Is the level of detail sufficient (not too vague, not overly verbose)?
- For ML/NLP work: Are model hyperparameters specified?

---

**B2b. Study Participant Selection & Demographics (0-5 points)**

**NOTE: THIS IS A CRITICAL ACCURACY CRITERION FOR THIS PAPER**

- **5 points (Excellent):** Participant selection is clearly described; demographics are explicit and appropriate
  - Sample size is justified (even if small)
  - Inclusion/exclusion criteria are stated
  - Demographics (age, education, background) are detailed
  - Selection method is non-arbitrary (not just "whoever was available")
  
- **4 points (Good):** Participant selection is mostly clear; minor demographic gaps
  - Sample size rationale exists but could be stronger
  - Most demographic details provided
  - Selection method is described but somewhat vague
  
- **3 points (Fair):** Participant selection is vague; significant demographic gaps
  - Sample size not justified; unclear why n=X was chosen
  - Demographics are incomplete or inconsistent
  - Selection method is unclear
  
- **2 points (Poor):** Minimal information on participants or demographics
  - No justification for sample size
  - Demographics largely missing
  - Selection method is not described
  
- **0-1 points (Unacceptable):** Participant information is missing or contradictory
  - Claims about participants appear unverified
  - Demographics are vague or appear fabricated
  - Contradictions between methodology and results sections

**RED FLAGS (Automatic Point Reduction if Found):**
- Participant demographics contradict between sections (e.g., claims "local university" but results show diverse backgrounds)
- Sample size not justified
- Demographics are vague ("students" without specifying level/age)
- Participant recruitment process is not explained
- Inclusion/exclusion criteria are missing

**Assessment Questions:**
- Could you recruit participants using the described selection criteria?
- Are the demographics CLEARLY stated and internally consistent throughout the paper?
- Is the sample size justified, even if small? (e.g., "pilot study with n=5" is acceptable if explicitly framed)
- Are there any contradictions between stated demographics and actual study context?
- Would this sample be acceptable for the claims being made?

**CRITICAL CHECK FOR THIS PAPER:**
- Does the paper claim participants were from "local university" but show diverse backgrounds?
  - This is a **FACTUAL ERROR** that warrants **-2 points minimum**
- Are participant descriptions consistent in Methodology, Results, and Discussion sections?
  - Inconsistencies indicate **lack of rigor**: **-1 to -2 points**

---

**B2c. Study Protocol & Data Collection (0-5 points)**
- **5 points (Excellent):** Protocol is detailed, replicable, and appropriate
  - Timing, procedures, and data collection methods are explicit
  - Study design (e.g., 3-day duration) is justified
  - Materials/platforms/instruments are specified (e.g., "Google Forms," "5-minute sessions")
  
- **4 points (Good):** Protocol is mostly clear but some details missing
  - General timeline is provided but some specifics vague
  - Data collection method is stated but not fully detailed
  
- **3 points (Fair):** Protocol is incomplete; significant gaps in procedure description
  - Timeline/procedure is vague
  - Data collection method is unclear
  
- **2 points (Poor):** Protocol is minimally described
  - Insufficient information to understand study flow
  - Data collection procedures are unclear
  
- **0-1 points (Unacceptable):** Protocol is missing or incomprehensible

**Assessment Questions:**
- Could you replicate this study using the protocol description?
- Are study sessions timed/tracked?
- Is the data collection method clearly specified?
- Are there potential confounds not addressed?
- Is the study duration justified?

---

**B2d. Evaluation Metrics & Statistical Approach (0-5 points)**
- **5 points (Excellent):** Evaluation metrics are clearly defined, justified, and appropriate
  - Primary metrics are explicitly stated (e.g., "Mean Absolute Deviation," "SUS score")
  - Statistical methods are justified for the sample size
  - Effect sizes are computed (Cohen's d, correlation, etc.)
  
- **4 points (Good):** Metrics are appropriate but could be more explicit or justified
  - Metrics are stated but rationale for choice is missing
  - Statistical methods are reasonable but not fully justified
  
- **3 points (Fair):** Metrics are identified but poorly justified
  - Choice of metric is unclear
  - Statistical approach may be inappropriate for sample size
  
- **2 points (Poor):** Metrics are vague or inappropriate
  - Unclear which metrics were actually computed
  - Statistical choices not justified
  
- **0-1 points (Unacceptable):** No clear evaluation metrics; statistics are missing or inappropriate

**RED FLAG for This Paper:**
- For small samples (n<10), check if:
  - Significance testing is properly qualified (e.g., "p < 0.001 but small sample limits generalizability")
  - Effect sizes are reported alongside p-values
  - Confidence intervals are provided
  - Results are explicitly framed as "preliminary" or "suggestive"
  - If none of these, **-2 to -3 points**

**Assessment Questions:**
- Are primary evaluation metrics explicitly named?
- Is the choice of metric justified?
- Are statistical methods appropriate for the sample size?
- Are effect sizes reported (not just p-values)?
- If p < 0.05, is this qualified given small sample size?
- Are confidence intervals provided?

---

**B2e. Limitations Acknowledgment (0-5 points)**
- **5 points (Excellent):** Clear acknowledgment of limitations; author demonstrates awareness of constraints
  - 3+ explicit limitations are stated
  - Each limitation is explained and contextualized
  - Limitations are realistic and specific (not generic)
  - Author shows how limitations affect interpretation
  
- **4 points (Good):** Limitations are identified but could be more thorough
  - 1-2 key limitations stated
  - Some explanation of impact
  
- **3 points (Fair):** Limitations are mentioned but superficially
  - Generic limitations (e.g., "small sample size") without specificity
  - Limited discussion of impact on findings
  
- **2 points (Poor):** Minimal limitation discussion
  - Only 1 limitation mentioned or vague references
  - No discussion of how limitations affect results
  
- **0-1 points (Unacceptable):** No limitations acknowledged
  - Paper presents results as if they are universally applicable
  - Author appears unaware of constraints
  - Red flag for rigor

**EXPECTATIONS FOR THIS PAPER (n=5, n=7, 3-day study):**
Should explicitly acknowledge:
1. Small sample sizes limit generalizability
2. 3-day temporal window doesn't capture long-term retention
3. Specific participant demographics (geographic, age, education level)
4. Token truncation constraint affects certain note types
5. Lack of control group limits causal inference
6. Any domain-specific limitations (biology/science topics only, etc.)

If <3 limitations stated or they are generic, **-2 points**.

**Assessment Questions:**
- Does the author acknowledge small sample size and its implications?
- Are limitations specific (not generic)?
- Does the paper explain how limitations affect the validity of findings?
- Are there limitations not mentioned that should be (e.g., temporal, geographic, demographic)?
- Is the framing appropriately cautious ("preliminary," "suggests," "appears") given limitations?

---

**B2 OVERALL SUBSECTION SCORE:** Average of B2a + B2b + B2c + B2d + B2e

**Scoring Guidance:**
- **20-25 points:** Rigorous methodology; sufficient detail for reproducibility
- **15-19 points:** Adequate methodology with minor gaps
- **10-14 points:** Methodology has significant gaps; reproducibility concerns
- **0-9 points:** Methodology is insufficient; major concerns for rigor

---

### B3. Results Presentation & Data Integrity
**Maximum Score: 20 points** | **Critical Component**

#### Scoring Rubric (5-point scale per criterion)

**B3a. Results Clarity & Organization (0-5 points)**
- **5 points (Excellent):** Results are clearly presented, well-organized, and directly address research objectives
  - Results are organized by objective or research question
  - Figures/tables are informative and properly labeled
  - Key findings are highlighted without editorial bias
  
- **4 points (Good):** Results are mostly clear and organized
  - Organization could be improved
  - Figures/tables are adequate but could be clearer
  
- **3 points (Fair):** Results are understandable but organization is poor
  - Reader must search for key findings
  - Figures/tables are present but not well-integrated
  
- **2 points (Poor):** Results are difficult to understand
  - Disorganized presentation
  - Key findings are buried or unclear
  
- **0-1 points (Unacceptable):** Results are confusing or incomprehensible
  - No clear presentation of findings
  - Reader cannot extract key takeaways

**Assessment Questions:**
- Are results organized logically (by research objective)?
- Do figures/tables directly support the text or seem disconnected?
- Are key findings clearly stated (not buried in text)?
- Are results presented objectively without interpretation mixed in?

---

**B3b. Statistical Rigor & Reporting (0-5 points)**

**CRITICAL FOR THIS PAPER (n=5, n=7 samples)**

- **5 points (Excellent):** Statistics are reported properly; limitations are acknowledged
  - Point estimates AND confidence intervals/SEM are provided
  - Effect sizes are reported (Cohen's d, correlation, etc.)
  - Appropriate qualifications for small sample size (e.g., "preliminary," "suggestive")
  - Statistical methods are clearly described
  
- **4 points (Good):** Statistics are mostly reported; minor gaps
  - Point estimates provided; confidence intervals present but incomplete
  - Effect sizes mostly reported
  - Some qualification of small sample size
  
- **3 points (Fair):** Statistics are partially reported; significant gaps
  - Only point estimates or only p-values (not both)
  - Effect sizes missing or not clearly stated
  - Small sample size not adequately qualified
  
- **2 points (Poor):** Statistics are minimally reported
  - Limited statistical reporting
  - No effect sizes
  - No acknowledgment of small sample limitations
  
- **0-1 points (Unacceptable):** Statistics are missing, inappropriate, or misleading
  - Results presented as statistically significant without proper qualification
  - Small sample size treated as large
  - p-values reported without effect sizes

**RED FLAGS (Automatic -2 points if found):**
- P-value reported as significant without confidence interval or effect size
  - Example: "p < 0.001" without "95% CI [X, Y]" or "Cohen's d = 1.24"
- Results from n=5 or n=7 treated as definitive without "preliminary" or "suggests" framing
- No acknowledgment that results may not be generalizable due to small n
- Contradictory statistics (e.g., SUS score changes between sections)
- Participant deviations or individual results are hidden rather than shown

**SPECIFIC CHECKS FOR THIS PAPER:**
- Is SUS score (87.5) reported WITH standard deviation (8.1) and range (78-96)?
- Is Mean Absolute Deviation (9.54 points) reported WITH SD (5.07)?
- Are Cohen's d (1.24) and p-value (p < 0.001) BOTH present?
- Is the small sample size (n=5, n=7) explicitly noted as limitation to generalizability?
- Are per-participant deviations explicitly shown (9.71, 5.03, 8.59, 16.66, 7.72)?

**Assessment Questions:**
- For each key result: Is the point estimate AND measure of uncertainty provided?
- Are effect sizes reported for main findings?
- Does the paper acknowledge that small sample size limits generalizability?
- Are results presented as "preliminary" given n < 30?
- Are statistics consistent between Methodology and Results sections?
- Are individual participant results shown or hidden?

---

**B3c. Figure & Table Quality (0-5 points)**
- **5 points (Excellent):** Figures/tables are informative, well-labeled, and enhance understanding
  - Captions are descriptive (not just "Results")
  - Axis labels include units; legends are clear
  - Figures/tables are self-explanatory
  - All figures/tables are referenced in text
  
- **4 points (Good):** Figures/tables are adequate
  - Captions could be more descriptive
  - Some axis labels or legends could be clearer
  
- **3 points (Fair):** Figures/tables exist but quality is poor
  - Captions are vague or missing
  - Unclear what figure/table is showing
  - Some figures/tables seem unnecessary or poorly integrated
  
- **2 points (Poor):** Figures/tables are minimally informative
  - Unclear what is being shown
  - Inadequate labeling or explanation
  
- **0-1 points (Unacceptable):** Figures/tables are missing, placeholder, or unintelligible
  - Placeholder figures (e.g., "Figure: [INSERT CHART HERE]")
  - Figures/tables do not match text descriptions

**RED FLAG (Automatic -1 point):**
- Any figure/table with placeholder text or empty boxes
  - This indicates incomplete work

**Assessment Questions:**
- Are all figure captions descriptive and self-explanatory?
- Do axis labels include units (e.g., "Similarity Score (0-100)" not just "Score")?
- Are legends clear and comprehensive?
- Is every figure/table referenced in the text?
- Do figures/tables actually contain data or are they placeholders?

---

**B3d. Result Consistency & Verification (0-5 points)**

**CRITICAL: Check for internal contradictions**

- **5 points (Excellent):** Results are internally consistent across all sections
  - Methodology section data matches Results section
  - Introduction objectives match Results findings
  - Appendix/supplementary data aligns with reported statistics
  
- **4 points (Good):** Results are mostly consistent; minor discrepancies
  - One or two small inconsistencies in reported values
  
- **3 points (Fair):** Some inconsistencies noted but generally coherent
  - Statistics vary slightly between sections (e.g., SUS score stated differently)
  - Individual results don't add up to summary statistics
  
- **2 points (Poor):** Significant inconsistencies
  - Key statistics contradict between sections
  - Results don't match stated methodology
  
- **0-1 points (Unacceptable):** Major contradictions or fabricated results
  - Results appear inconsistent with study design
  - Statistics don't add up (e.g., n=5 but 10 participants reported)
  - Results seem inflated or unlikely given method

**RED FLAGS (Automatic -2 to -3 points if found):**
- SUS score is different in different sections (e.g., 73.1 in one place, 87.5 in another)
  - CRITICAL: Verify which is correct
- Participant demographics change between sections (e.g., "local university" vs. "diverse backgrounds")
- Individual results don't match group summary (e.g., participant deviations don't average to reported MAD)
- Sample size changes (e.g., n=5 in Methods, n=7 in Results)
- Results contradict what was described in Methodology

**SPECIFIC VERIFICATION FOR THIS PAPER:**
- Verify: SUS score = 87.5 (not 73.1) throughout
- Verify: MAD = 9.54 points (not Pearson correlation)
- Verify: n=5 for scoring accuracy; n=7 for usability (not vice versa)
- Verify: Participants described as "diverse" in Methodology AND Results (consistent)
- Verify: Individual deviations sum correctly (9.71+5.03+8.59+16.66+7.72 should average ~9.54)

**Assessment Questions:**
- Are statistics reported consistently throughout the paper?
- Do individual results (e.g., per-participant scores) aggregate to reported summary statistics?
- Is sample size consistent across sections?
- Are participant demographics described consistently?
- Do results match what was described in Methodology?

---

**B3 OVERALL SUBSECTION SCORE:** Average of B3a + B3b + B3c + B3d

**Scoring Guidance:**
- **18-20 points:** Results are clearly presented, statistically rigorous, and consistent
- **14-17 points:** Results are adequate with minor presentation or consistency issues
- **10-13 points:** Results have moderate issues (vague presentation, incomplete statistics, or inconsistencies)
- **0-9 points:** Results are poorly presented, statistically incomplete, or contradictory

---

### B4. Discussion & Interpretation
**Maximum Score: 15 points** | **Important Component**

#### Scoring Rubric (5-point scale per criterion)

**B4a. Interpretation of Results (0-5 points)**
- **5 points (Excellent):** Results are interpreted thoughtfully; author explains what findings mean
  - Findings are contextualized within research objectives
  - Implications are clearly stated
  - Interpretation is not overstated given limitations
  
- **4 points (Good):** Results are interpreted but could be deeper
  - Basic interpretation present
  - Some discussion of implications
  
- **3 points (Fair):** Results are partially interpreted
  - Limited explanation of findings' significance
  - Interpretation is sometimes unclear or implicit
  
- **2 points (Poor):** Minimal interpretation; reader must infer meaning
  - Results presented without explaining implications
  - Discussion of findings is superficial
  
- **0-1 points (Unacceptable):** Results are unexplained or misinterpreted
  - Author doesn't explain what results mean
  - Interpretation contradicts stated objectives

**Assessment Questions:**
- Does the author explain what the findings mean in context?
- Are implications for the field/practice discussed?
- Is interpretation appropriately cautious given small sample size?
- Do findings support the stated research objectives?

---

**B4b. Connection to Related Work (0-5 points)**
- **5 points (Excellent):** Discussion connects findings to prior literature; positions work within research landscape
  - Results are compared to prior studies
  - Similarities and differences are discussed
  - Contribution relative to prior work is clear
  
- **4 points (Good):** Some connection to related work is made
  - Comparisons to prior work exist but could be more thorough
  
- **3 points (Fair):** Limited connection to related work
  - Findings are discussed in isolation; weak link to literature
  
- **2 points (Poor):** Minimal engagement with related work in Discussion
  - Feels disconnected from research landscape
  
- **0-1 points (Unacceptable):** No connection to related work
  - Discussion ignores existing literature

**Assessment Questions:**
- How do findings compare to similar prior studies?
- Does the author position their work within the broader research context?
- Is novelty relative to prior work clearly articulated?

---

**B4c. Limitations Discussion (0-5 points)**
- **5 points (Excellent):** Limitations are thoroughly discussed; author demonstrates rigorous self-critique
  - 3+ limitations are discussed in depth
  - Impact of each limitation on findings is explained
  - Limitations are used to contextualize confidence in results
  
- **4 points (Good):** Limitations are discussed but somewhat superficially
  - 2-3 limitations mentioned
  - Some discussion of impact
  
- **3 points (Fair):** Limitations are mentioned but not deeply analyzed
  - Generic limitations ("small sample") without specificity
  - Limited discussion of how limitations affect interpretation
  
- **2 points (Poor):** Minimal limitations discussion
  - One or fewer limitations discussed
  - Little explanation of impact
  
- **0-1 points (Unacceptable):** Limitations are not acknowledged
  - Paper presents results as if they are definitive

**RED FLAG if NOT present:**
- Explicit acknowledgment that small sample size (n=5, n=7) limits generalizability
- Temporal limitation (3-day study doesn't capture long-term learning)
- Participant population specificity (may not generalize beyond specific demographics)
- Token truncation limitation and its potential impact on certain note types

If any of these are missing, **-1 to -2 points**.

**Assessment Questions:**
- Are limitations explicitly stated in Discussion section?
- Is each limitation explained and its impact on findings discussed?
- Does author relate limitations back to confidence in findings?
- Are limitations realistic (not generic platitudes)?

---

**B4 OVERALL SUBSECTION SCORE:** Average of B4a + B4b + B4c

**Scoring Guidance:**
- **13-15 points:** Thorough, nuanced discussion; appropriate confidence calibration
- **10-12 points:** Adequate discussion with room for improvement
- **7-9 points:** Discussion is present but superficial
- **0-6 points:** Limited or absent discussion; poor contextualization

---

## SECTION C: WRITING QUALITY & PRESENTATION
**Maximum Score: 15 points**

### C1. Writing Quality & Clarity
**Maximum Score: 8 points** (5-point base + 3-point bonus for excellence)

- **5 points (Excellent):** Writing is clear, concise, well-organized; minimal errors
  - Ideas flow logically
  - Technical terminology is used correctly
  - Grammar and spelling are correct
  - Sentences are clear (not convoluted)
  
- **4 points (Good):** Writing is clear with minor issues
  - Generally well-organized; one or two sections could flow better
  - Occasional grammar/spelling errors that don't impede understanding
  - Most sentences are clear
  
- **3 points (Fair):** Writing is understandable but has clarity issues
  - Organization could be improved
  - Several grammar/spelling errors
  - Some sentences are convoluted or unclear
  
- **2 points (Poor):** Writing has significant clarity issues
  - Many grammar/spelling errors
  - Poor organization; hard to follow
  - Unclear or awkward phrasing throughout
  
- **1 point (Very Poor):** Writing is difficult to read
  - Pervasive errors; communication is impaired
  
- **0 points (Unacceptable):** Writing is incomprehensible

**Bonus Points (up to +3):**
- +1: Excellent logical flow and organization
- +1: Technical writing demonstrates mastery of subject matter
- +1: Writing style is engaging for peer-reviewed venue

**Assessment Questions:**
- Is the paper easy to follow logically?
- Are there distracting grammar/spelling errors?
- Is technical terminology used correctly?
- Are complex ideas explained clearly?
- Is the writing style appropriate for IEEE venue?

---

### C2. Figure Captions & Table Descriptions
**Maximum Score: 4 points**

- **2 points:** Captions are descriptive; reader understands figure/table without reading surrounding text
- **1 point:** Captions exist but are minimal; context needed from text
- **0 points:** Captions are missing or uninformative

- **2 points:** Figure/table data is clearly labeled (axes have units, legends are clear)
- **1 point:** Labeling exists but could be clearer
- **0 points:** Figures/tables are poorly labeled or unclear

**Assessment Questions:**
- Is each figure/table caption self-explanatory?
- Are axis labels complete (including units)?
- Are legends clear and comprehensive?

---

### C3. Citation Format & Bibliography
**Maximum Score: 3 points**

- **3 points:** All citations are in IEEE format [1], [2]...; Bibliography matches cited references; format is consistent
- **2 points:** Citation format is mostly correct; minor inconsistencies
- **1 point:** Citation format has multiple errors or inconsistencies
- **0 points:** Citation format is incorrect or bibliography is missing

**Assessment Questions:**
- Are citations in IEEE numeric format [1], [2]...?
- Is every citation in Bibliography cited in text?
- Are all citations consistent in format?
- Are references properly formatted (author, year, title, venue)?

---

**SECTION C OVERALL SCORE:** C1 + C2 + C3 (out of 15 points)

---

## SECTION D: NOVELTY & SIGNIFICANCE
**Maximum Score: 10 points**

### D1. Novelty Assessment (0-5 points)
- **5 points (Excellent):** Clear novel contribution that advances the field
  - Application of existing method to new domain
  - Improvement over existing approaches
  - New insight or finding
  
- **4 points (Good):** Moderate novelty; incremental advance
  - Applies known methods to new context with adequate results
  
- **3 points (Fair):** Limited novelty; mostly application of existing work
  - Uses existing methods without substantial improvement
  - Contribution is incremental
  
- **2 points (Poor):** Minimal novelty
  - Appears to be straightforward application of existing method
  - Little insight or advancement
  
- **0-1 points (Unacceptable):** No clear novelty
  - Reproduces existing work without addition
  - Unclear what is new

**Assessment Questions:**
- What is genuinely NEW in this work compared to prior papers?
- Is the novelty the methodology, application, findings, or combination?
- Is the novelty significant enough to merit publication?
- Is novelty overstated relative to actual contribution?

---

### D2. Significance & Impact Potential (0-5 points)
- **5 points (Excellent):** Findings have clear significance for the field; potential for impact
  - Results could inform practice or policy
  - Contribution is valuable for community
  - Findings are surprising or challenging to conventional wisdom
  
- **4 points (Good):** Work has moderate significance
  - Findings are useful for field
  - Impact is real but modest
  
- **3 points (Fair):** Significance is limited or unclear
  - Contribution is narrow or incremental
  - Impact is unclear
  
- **2 points (Poor):** Minimal significance
  - Work feels disconnected from field needs
  - Impact is questionable
  
- **0-1 points (Unacceptable):** Work appears trivial or without merit

**Assessment Questions:**
- Do results have implications for educators, researchers, or practitioners?
- Could findings influence future research?
- Are findings surprising or confirmatory?
- Is the contribution proportional to effort/scope?

---

**SECTION D OVERALL SCORE:** D1 + D2 (out of 10 points)

---

## SECTION E: OVERALL ASSESSMENT & RECOMMENDATION

### Final Score Calculation

| Section | Max Points | Score |
|---------|-----------|-------|
| A. Administrative Compliance | 18 | __/18 |
| B1. Research Problem & Motivation | 15 | __/15 |
| B2. Methodology | 25 | __/25 |
| B3. Results & Data Integrity | 20 | __/20 |
| B4. Discussion | 15 | __/15 |
| C. Writing Quality & Presentation | 15 | __/15 |
| D. Novelty & Significance | 10 | __/10 |
| **TOTAL** | **118** | **__/118** |

---

### Score Interpretation

**100-118 points (85-100%) → STRONG ACCEPT**
- Paper is well-executed, novel, and ready for publication
- Minor revisions may be suggested
- Recommended for presentation

**85-99 points (72-84%) → ACCEPT**
- Paper makes solid contribution; methodology is sound
- May recommend minor revisions before publication
- Suitable for conference presentation

**70-84 points (59-71%) → WEAK ACCEPT / BORDERLINE ACCEPT**
- Paper has merit but has notable gaps or weaknesses
- Revisions recommended; potentially major revision needed
- Borderline for acceptance; may be accepted with significant revisions
- **RED FLAG: Small sample size must be appropriately qualified**

**55-69 points (47-58%) → REJECT / MAJOR REVISIONS REQUIRED**
- Significant issues that require major revision
- Methodology or results have notable problems
- Recommend rejection unless major improvements are made
- **If in this range, identify specific issues blocking acceptance**

**<55 points (<47%) → STRONG REJECT**
- Fundamental issues with research design, execution, or presentation
- Not suitable for publication at this venue
- Should not be accepted without extensive reworking

---

### Recommendation Categories

**☑️ ACCEPT** (Score >85)
- Paper is suitable for publication at TENCON 2026
- Recommendation: Accept, with optional minor revisions

**△ MAJOR REVISION** (Score 70-84)
- Paper has merit but requires substantial improvements
- Recommendation: Reject initially; invite resubmission after major revisions
- Key issues must be addressed before acceptance

**✕ REJECT** (Score <70)
- Paper has significant issues not suitable for publication at this venue
- Recommendation: Reject; authors should address fundamental issues and consider alternative venues

**SPECIAL FLAG: ADMINISTRATIVE REJECTION** (Scores in Section A = FAIL)
- If ANY criterion in Section A fails (page count, placeholder text, similarity >30%, plagiarism detected)
- Recommendation: DESK REJECT without further review
- Note: Paper is not submission-ready

---

## SECTION F: SPECIFIC RED FLAGS FOR THIS PAPER

### Critical Issues to Verify

**F1. Factual Accuracy - MUST CHECK**
- [ ] Participant demographics are consistent across Introduction, Methodology, Results, Discussion
  - Red flag: Claims "local university" in one place but "diverse backgrounds" elsewhere
  - **Action:** Highlight any contradictions
  
- [ ] SUS score is consistently reported as 87.5 (not 73.1) throughout paper
  - Red flag: Different values in different sections
  - **Action:** Flag inconsistency; deduct -2 points if found
  
- [ ] Mean Absolute Deviation is 9.54 points (not Pearson correlation 0.78)
  - Red flag: Statistical method changes between sections
  - **Action:** Note which is correct; deduct -2 points if inconsistency found
  
- [ ] Sample sizes: n=5 for scoring accuracy, n=7 for usability
  - Red flag: Reversed or inconsistent values
  - **Action:** Verify consistency; flag if wrong

**F2. Placeholder Removal - MUST CHECK**
- [ ] Zero instances of [PLACEHOLDER], [TODO], [INSERT], [CITATION NEEDED]
  - Red flag: Any placeholder text found
  - **Action:** Automatic -5 points per instance; note for desk rejection if any found
  
- [ ] All figure captions are descriptive, not empty or placeholder
  - Red flag: "Figure: [INSERT DESCRIPTION]" or similar
  - **Action:** Flag as incomplete; -1 point per instance

**F3. Qualifier Language - SHOULD CHECK**
- [ ] Small sample size (n=5, n=7) is appropriately qualified with:
  - "Preliminary," "suggests," "appears," "may," "indicative"
  - NOT stated as definitive or universally applicable
  - Red flag: Results presented as certain without qualifiers
  - **Action:** Deduct -1 to -2 points if results are overstated

**F4. Term Consistency - SHOULD CHECK**
- [ ] "Consol" is used consistently (not "Consolidated Learning Environment")
  - Red flag: Multiple different names for same system
  - **Action:** Deduct -1 to -2 points if terminology is confused

**F5. Em Dash Removal - NICE TO CHECK**
- [ ] Zero em dashes (—); replaced with parentheses or colons
  - Minor issue but can suggest rushed work
  - **Action:** Note if em dashes present; not critical but minor style issue

---

## SECTION G: REVIEWER DECISION MATRIX

### Use this matrix to arrive at final recommendation

**START HERE:**

**Step 1: Administrative Compliance Check (Section A)**
- If ANY fail: → **DESK REJECT** (Stop evaluation)
- If ALL pass: → Continue to Step 2

**Step 2: Research Quality Check (Sections B1-B4, average)**
- If average <3/5 (< 12/20 for subsection): → **STRONG REJECT** (Score likely <55)
- If average 3-3.5/5 (12-14/20): → **WEAK ACCEPT** (Major revisions needed; Score 55-84)
- If average >3.5/5 (>14/20): → Continue to Step 3

**Step 3: Methodology Rigor Check (Section B2)**
- If <12/25 or participant demographics contradictory: → **MAJOR REVISION** (Score 55-84)
- If ≥12/25 and consistent: → Continue to Step 4

**Step 4: Results Integrity Check (Section B3)**
- If <10/20 or major inconsistencies: → **MAJOR REVISION** (Score 55-84)
- If ≥10/20 and consistent: → Continue to Step 5

**Step 5: Overall Assessment**
- Calculate total score (sum all sections)
- Use score interpretation (see E. Overall Assessment section)
- Provide recommendation: ACCEPT, MAJOR REVISION, or REJECT

---

## SECTION H: REVIEWER COMMENT TEMPLATE

**For AI reviewer: Use this format for final comments to author**

### Summary Comment
[1-2 sentences: Overall assessment of paper]

### Strengths
- [At least 2-3 specific strengths]
- Examples: clear writing, sound methodology, novel contribution, appropriate sample, good limitations acknowledgment

### Major Concerns
- [List any scores <10/20 or inconsistencies found]
- Examples: small sample size not qualified, contradictory statistics, weak motivation, incomplete methodology

### Minor Concerns
- [List any scores 11-14/20 or presentation issues]
- Examples: could improve figure quality, some grammar issues, citations incomplete

### Questions for Author
- [2-3 specific clarifying questions based on review]
- Examples: "How was sample size of n=5 determined?", "Can you clarify the SUS score discrepancy between sections?"

### Detailed Comments by Section
[Provide score and 2-3 sentences for each major section (B1, B2, B3, B4)]

### Recommendation
[ACCEPT / MAJOR REVISION / REJECT]

**If MAJOR REVISION:** "Please address the following before resubmission: [List 3-5 specific issues]"

---

## APPENDIX: IEEE & TENCON Conference Standards Reference

### TENCON 2026 Guidelines (Confirmed)
- Submission deadline: May 19, 2026
- Format: IEEE IEEEtran class, 5-page maximum
- Single-blind review (author anonymous to reviewers initially)
- Similarity threshold: <30% (>30% is auto-rejection)
- Venue scope: Computing & Computational Intelligence, IEEE Region 10
- In-person requirement: Mandatory attendance for presentation

### IEEE Conference Paper Standards (Generic)
- Typical review criteria: originality, technical soundness, clarity, significance, comparison to prior work
- Typical reviewer recommendation categories: Accept, Major Revision, Minor Revision, Reject
- Typical acceptance rate: 25-40% at competitive venues
- Small sample size (n<30) requires explicit qualification and effect sizes
- Reproducibility is paramount: sufficient detail for replication

### Common Rejection Reasons
1. Insufficient novelty (reproduces existing work)
2. Poor methodology (unclear, unreplicable, inappropriate)
3. Weak experimental results (small sample, high uncertainty, limited scope)
4. Poor presentation (unclear writing, missing details, organizational issues)
5. Plagarism/similarity (>30% or inadequate attribution)
6. Out of scope (not relevant to venue)
7. Lack of rigor (no limitations, overstated claims, statistical errors)

---

## FINAL INSTRUCTIONS FOR AI REVIEWER

**You are simulating a rigorous IEEE TENCON conference peer reviewer. Your task is to:**

1. **Read the provided conference paper thoroughly**
2. **Score each section using the rubrics above** (be specific; not lenient)
3. **Identify any RED FLAGS listed in Section F** (factual errors, inconsistencies, placeholders)
4. **Calculate total score** using the matrix in Section E
5. **Provide detailed comments** using the template in Section H
6. **Issue final recommendation:** ACCEPT, MAJOR REVISION, or REJECT
7. **Justify recommendation** with specific evidence from rubric scores

**Tone Guidelines:**
- Be rigorous but fair; base all critiques on rubric criteria
- Cite specific evidence (page number, quote) when identifying issues
- Distinguish between major issues (blocking acceptance) and minor issues (could improve clarity)
- If sample size is small, check that it is appropriately qualified with language like "preliminary," "suggests," "appears"
- If participant demographics are vague or contradictory, flag as critical issue
- If statistics are incomplete (only p-values, no effect sizes), flag as methodological concern

**Do NOT:**
- Make subjective judgments beyond rubric criteria
- Accept lenient framing of small sample sizes
- Overlook inconsistencies or contradictions
- Give credit for claimed contributions without evidence
- Accept generic limitations without specificity

---

**END OF REVIEW FRAMEWORK**

**Document prepared for:** Rigorous peer review simulation  
**Intended use:** Objective evaluation of IEEE TENCON 2026 conference submissions  
**Rigor level:** HIGH (equivalent to actual venue review standards)
