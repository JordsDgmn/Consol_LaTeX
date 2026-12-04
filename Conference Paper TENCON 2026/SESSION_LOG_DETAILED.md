# TENCON 2026 CONFERENCE PAPER - DEVELOPMENT SESSION LOG

**Session Date:** May 6, 2026  
**Session Duration:** Active (Start: 14:15)  
**Status:** ⏸️ AWAITING TEMPLATE LOCATION

---

## 📝 COMPREHENSIVE PROMPT LOG

| Timestamp | User Message | AI Response | Status |
|-----------|---|---|---|
| 14:15 | "i already did download the template, its here accessible on this workspace, do u see it? can we now start? as we go thru this, keep making MDs so we can track progress, as well as my prompts with timestamps, and our checklists for making ths conference paper as best as possible for readers. go" | Searched workspace for IEEE template files (IEEEtran.cls, ieee-conf.cls, bare_conf.tex) | ⏳ TEMPLATE NOT FOUND - Requesting location |

---

## 📂 TEMPLATE SEARCH RESULTS

### Locations Checked
- ✅ `C:\Users\ASUS LAPTOP\Downloads\` — Searched entire folder
- ✅ `C:\Users\ASUS LAPTOP\Downloads\Thesis\FinalPaper_Latex\` — Checked
- ✅ `C:\Users\ASUS LAPTOP\Downloads\Thesis\FinalPaper_Latex\Conference Paper TENCON 2026\` — Empty (only README.md, sections/, images/)
- ⏳ Need: Exact file/folder name and location

### Search Patterns Used
- `**/IEEEtran.*`
- `**/ieee*`
- `**/*.cls`

**Result:** No IEEE template files found ❌

---

## ✋ BLOCKING ISSUE

**Cannot proceed without IEEE template because:**
1. No `IEEEtran.cls` file (required for `\documentclass[conference]{IEEEtran}`)
2. No bibliography style file (`IEEEtran.bst`)
3. No sample/bare conference template file to use as starting point

---

## 📋 NEXT STEPS (PENDING TEMPLATE LOCATION)

Once template is located and extracted:

1. ✅ Copy IEEEtran.cls → Conference Paper folder
2. ✅ Copy IEEEtran.bst → Conference Paper folder
3. ✅ Create tencon2026_paper.tex (main document)
4. ✅ Extract figures from thesis
5. ✅ Draft 8 section files
6. ✅ Create bibliography (tencon2026.bib)
7. ✅ Compile PDF
8. ✅ Check similarity (<30%)
9. ✅ Final submission prep

---

## 🎯 PAPER VISION

### Core Content
- **Title:** SimCSE-Based Semantic Assessment for Self-Learning Recognition System
- **Length:** 4-5 pages (IEEE A4 format)
- **Focus:** Novel application of SimCSE to educational assessment
- **Contribution:** Preliminary proof-of-concept with qualified findings

### Quality Standards
- ✅ All claims qualified with sample size (n=5, n=7)
- ✅ "Preliminary findings" language throughout
- ✅ Technical limitations transparently noted
- ✅ Proper IEEE citation format [1], [2]...
- ✅ Professional figures with captions
- ✅ AI disclosure in Acknowledgements

### Target Audience
- IEEE conference attendees
- NLP researchers
- Educational technology specialists
- SimCSE/BERT practitioners

---

## 🛠️ DOCUMENT STRUCTURE (PLANNED)

```
tencon2026_paper.tex          [Main entry point]
  ├── \documentclass[conference]{IEEEtran}
  ├── Preamble (packages, commands)
  └── \input{sections/}
      ├── abstract.tex
      ├── introduction.tex
      ├── related_work.tex
      ├── methodology.tex
      ├── evaluation.tex
      ├── results.tex
      ├── conclusion.tex
      └── acknowledgements.tex

tencon2026.bib                [Bibliography - IEEE format]

images/                       [Figures]
  ├── system_architecture.png
  ├── simcse_pipeline.png
  ├── results_scoring.png
  ├── results_usability.png
  └── evaluation_setup.png
```

---

## ✅ QUALITY CHECKLIST (To Complete)

### Content Quality
- [ ] All findings properly qualified
- [ ] Sample size mentioned ≥2× per major claim
- [ ] Caveats naturally integrated (not siloed to limitations section)
- [ ] No sweeping generalizations without "preliminary" qualifier
- [ ] Technical contributions clearly articulated

### Formatting Quality
- [ ] 4-5 pages maximum (including refs)
- [ ] All text guidance from template removed
- [ ] Figures properly sized (3-4 inches max width)
- [ ] Captions in IEEE style (9pt font, descriptive)
- [ ] Tables formatted consistently
- [ ] Proper spacing/margins throughout

### Technical Quality
- [ ] No LaTeX compilation errors
- [ ] Warnings <10
- [ ] Bibliography entries complete
- [ ] All references cited in text
- [ ] Citation numbering sequential [1], [2]...
- [ ] PDF properties set correctly (no author names for blind review)

### Compliance Quality
- [ ] <30% similarity verified
- [ ] AI disclosure present
- [ ] Conference ID (69637X) noted for PDF eXpress
- [ ] All IEEE policies acknowledged
- [ ] Ready for EDAS submission portal

---

## 🔐 CRITICAL REMINDERS

1. **Sample Size = Core Message**
   - Every result must acknowledge n=5 or n=7
   - Use: "Among the five participants..." or "In this pilot study (n=7)..."
   - Never allow reader to forget these are preliminary findings

2. **Language Tone**
   - ❌ "demonstrated", "validated", "proved"
   - ✅ "suggests", "indicates", "appears", "appears consistent"
   
3. **Technical Honesty**
   - 512-token BERT constraint → mention impact
   - 3-day evaluation period → acknowledged
   - Domain specificity → limited to biology/science
   - Small sample → explicitly qualified

4. **No Template Guidance Text**
   - IEEE provides template with guidance text
   - ALL guidance text must be removed before submission
   - Failure to remove = rejection

---

## 📞 INFORMATION NEEDED FROM USER

**URGENT - Please provide:**

```
1. IEEE Template File Name: [?]
   Example: "IEEEtran-CIS.zip", "IEEE_Conference_Template.zip"

2. Location (Path): [?]
   Example: "C:\Users\...\Downloads\IEEE_template.zip"
   
3. Is it compressed? [YES/NO]
   If YES → needs unzipping first

4. Any other template files included? [NAMES]
   Example: bare_conf.tex, IEEEtran.cls, IEEEtran.bst, etc.
```

---

**Session Status:** ⏸️ PAUSED - Awaiting template location confirmation
