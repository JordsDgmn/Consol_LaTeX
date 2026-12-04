# TENCON 2026 Conference Paper - Work Session Tracking

**Session Start:** May 6, 2026  
**Status:** ACTIVE  
**Project Phase:** Paper Development Initiation

---

## 📝 PROMPT LOG WITH TIMESTAMPS

| Timestamp | User Prompt | AI Action | Status |
|-----------|-------------|-----------|--------|
| May 6, 14:15 | "i already did download the template, its here accessible on this workspace, do u see it? can we now start?" | Searching for IEEE template files | ⏳ PENDING - Template location needed |

---

## 🎯 PROJECT OBJECTIVES

### Primary Goal
Create a 3-5 page IEEE-formatted conference paper for TENCON 2026 based on Consol thesis research

### Key Requirements
- [ ] IEEE Conference format (A4 page size)
- [ ] SimCSE-based educational assessment focus
- [ ] 3-5 page total length
- [ ] Similarity <30% 
- [ ] AI disclosure in Acknowledgements
- [ ] Small sample size (n=5, n=7) clearly qualified throughout
- [ ] PDF ready for EDAS submission

---

## 📂 FOLDER STRUCTURE CHECKLIST

```
Conference Paper TENCON 2026/
├── README.md                           ✅ Created
├── sections/                           ✅ Created
│   ├── abstract.tex                    ⏳ Pending
│   ├── introduction.tex                ⏳ Pending
│   ├── related_work.tex                ⏳ Pending
│   ├── methodology.tex                 ⏳ Pending
│   ├── evaluation.tex                  ⏳ Pending
│   ├── results.tex                     ⏳ Pending
│   ├── conclusion.tex                  ⏳ Pending
│   └── acknowledgements.tex            ⏳ Pending
├── images/                             ✅ Created
│   ├── system_architecture.png         ⏳ To extract
│   ├── simcse_pipeline.png             ⏳ To extract
│   ├── results_scoring.png             ⏳ To extract
│   ├── results_usability.png           ⏳ To extract
│   └── evaluation_setup.png            ⏳ To extract
├── tencon2026_paper.tex                ⏳ Pending (main doc)
├── tencon2026.bib                      ⏳ Pending (bibliography)
└── [IEEE template files]               ❓ LOCATION UNKNOWN
```

---

## ✅ COMPLETED SETUP TASKS

- [x] Created TENCON2026_CONFERENCE_PAPER_PLAN.md (main context document)
- [x] Created Conference Paper TENCON 2026 folder structure
- [x] Created README.md with quick reference guide
- [x] Documented all IEEE requirements & deadlines
- [x] Listed critical sample size handling guidelines
- [x] Created this tracking document

---

## ⏳ IMMEDIATE NEXT STEPS

1. **CRITICAL:** Locate IEEE template files
   - Search: Conference paper TENCON 2026 folder
   - Alternative locations to check: Downloads, Desktop, Documents
   - If not found: Download from https://www.overleaf.com/gallery/tagged/ieee-official

2. Copy template files to:
   ```
   Conference Paper TENCON 2026/
   ├── IEEEtran.cls
   ├── IEEEtran.bst
   └── bare_conf.tex (or similar template main file)
   ```

3. Extract key figures from thesis:
   - System architecture diagram
   - SimCSE pipeline visualization
   - Scoring accuracy results chart
   - Usability assessment results
   - Evaluation methodology diagram

4. Create main `tencon2026_paper.tex` document

5. Draft paper sections in order:
   - Abstract (150-250 words)
   - Introduction (0.75 page)
   - Related Work (0.5 page)
   - Methodology (0.75 page)
   - Evaluation (0.75 page)
   - Results & Discussion (1 page)
   - Conclusion & Future Work (0.5 page)

---

## 🔍 CRITICAL CONTENT GUIDELINES

### Must Include
- [x] Sample sizes: n=5 (scoring), n=7 (usability) - THROUGHOUT
- [x] "Preliminary findings" language for all results
- [x] 512-token BERT limitation mention
- [x] 3-day evaluation period caveat
- [x] No definitive claims (use "suggests", "indicates", "appears")
- [x] AI disclosure list in Acknowledgements
- [x] Thesis citations to established theory

### Must Avoid
- [ ] Using "demonstrated", "validated", "proved"
- [ ] Claiming definitively about generalizability
- [ ] Overstating results beyond study scope
- [ ] Missing sample size context in any section
- [ ] Guidance text from IEEE template

---

## 📊 CONTENT SOURCING FROM THESIS

### Sources to Adapt
- Ch1 Introduction → Conference Introduction
- Ch2 Related Work (abbreviated) → RRL section
- Ch3 Theoretical Framework → Condensed for Methodology
- Ch4 Implementation Details (select) → Methodology (1/2 page)
- Ch5 Results & Discussion → Results section (1 page, qualified)
- Ch5 Limitations → Fully integrated into all sections
- Ch6 Contributions → Part of Introduction & Conclusion

### Figures to Extract
- [ ] Basic system architecture (from Ch4)
- [ ] SimCSE pipeline diagram (from Ch4)
- [ ] Scoring accuracy results (from Ch5 Fig 5.1)
- [ ] User satisfaction metrics (from Ch5 usability)
- [ ] Theoretical architecture (from Ch3)

---

## 📋 QUALITY CHECKLIST (To Build)

### Pre-Draft Phase
- [ ] IEEE template files obtained & verified
- [ ] All thesis figures extracted at 300 DPI
- [ ] Bibliography references compiled (IEEE format)
- [ ] Sample size language guide prepared
- [ ] AI disclosure statement drafted

### Draft Phase
- [ ] Abstract: 150-250 words, compelling hook
- [ ] Introduction: Problem statement + Consol relevance
- [ ] RRL: 3-5 key works, properly cited
- [ ] Methodology: Clear but concise (avoid over-detail)
- [ ] Evaluation: Study design + limitations upfront
- [ ] Results: Findings + caveats integrated
- [ ] Conclusion: Contributions + future work

### Review Phase
- [ ] Page count: 4-5 pages maximum
- [ ] Margin check: IEEE standard (0.75")
- [ ] Figure quality: All readable, properly captioned
- [ ] Reference format: IEEE style [1], [2]...
- [ ] Grammar & clarity review
- [ ] Similarity check: <30%
- [ ] PDF compilation: No errors/warnings <10

---

## 🎓 CITATION STRATEGY

### Must Cite (Thesis Origins)
- Karpicke & Roediger (2008) - Retrieval practice
- Deterding et al. (2011) - Gamification theory
- Cognitive load theory references
- BERT/SimCSE original papers
- Previous edu-tech work

### Target: 10-12 References (conference appropriate)

---

## 📅 TIMELINE ESTIMATE

| Phase | Duration | Target Completion |
|-------|----------|------------------|
| Setup & template | 1 hour | Now |
| Content extraction | 2 hours | +2 hrs |
| Section drafting | 4-5 hours | +7 hrs |
| Review & polish | 2 hours | +9 hrs |
| Similarity check & fixes | 1 hour | +10 hrs |
| Final PDF prep | 1 hour | +11 hrs |
| **TOTAL** | **~11 hours** | May 6-7, 2026 |

---

## ⚠️ RISK FACTORS

1. **Template Location Unknown** - May delay start
2. **Figure Extraction** - Quality/resolution issues possible
3. **Page Count** - Content compression challenge
4. **Similarity Rating** - Must monitor throughout drafting
5. **Technical Details** - Balance between rigor and brevity

---

## 🎯 SUCCESS CRITERIA

Paper will be considered "ready" when:
- ✅ 4-5 pages of IEEE-compliant content
- ✅ All sections qualify sample sizes appropriately
- ✅ No guidance text from template remains
- ✅ Similarity <30% verified
- ✅ PDF compiles without errors
- ✅ All figures properly integrated
- ✅ AI disclosure present
- ✅ Ready for EDAS submission

---

## 📞 QUESTIONS FOR USER

1. **Where is the IEEE LaTeX template downloaded?** (Exact path needed)
2. Should we list all co-authors or use generic placeholder?
3. Do you have Turnitin/similarity checker access for testing?

---

**Session Status:** Ready to proceed once template location confirmed
