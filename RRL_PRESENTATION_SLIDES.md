# Literature Comparison & Research Gaps Analysis
## Presentation Slides for Thesis Defense

---

## Slide 1: Overview of Reviewed Literature

### Three Key Studies Analyzed:

1. **Stojanovic et al. (2020)** - App-Based Habit Building
   - Focus: Motivational interference & study habit formation
   - 91 students, 6 weeks, 2,574 habit repetitions

2. **Tran et al. (2022)** - Quizlet for Vocabulary Retention  
   - Focus: Mobile flashcards for vocabulary learning
   - 30 high school students, 8 weeks, 24 tests

3. **Baars et al. (2022)** - Mobile App for Self-Regulated Learning
   - Focus: SRL support with gamification (Ace Your Self-Study App)
   - First-year university students, 5 weeks, 22 study strategies

---

## Slide 2: Feature Comparison Matrix

| Feature | Stojanovic (2020) | Tran (2022) | Baars (2022) | **Consol** |
|---------|-------------------|-------------|--------------|------------|
| **Semantic Similarity Models** | ✗ | ✗ | ✗ | **✓** |
| **Progress Tracking** | ✗ | ✓ | ✓ | **✓** |
| **Knowledge Consolidation Focus** | ✗ | ✗ | ✓ | **✓** |
| **Flexible Note Structures** | ✗ | ✗ | ✗ | **✓** |
| **Performance Feedback** | ✗ | ✓ | ✓ | **✓** |
| **App with Interactive UI** | ✓ | ✓ | ✓ | **✓** |
| **NLP for Understanding** | ✗ | ✗ | ✗ | **✓** |

---

## Slide 3: Critical Research Gaps - Consolidated Overview

### What Exists in Current Literature:

| Research Gap Area | Stojanovic et al. (2020) | Tran et al. (2022) | Baars et al. (2022) |
|-------------------|--------------------------|-------------------|---------------------|
| **Semantic Understanding** | ✗ Only tracks repetition frequency | ✗ Exact match for vocabulary | ✗ Self-reported understanding |
| **Retrieval Practice** | ✗ Habit logging, no testing | ✗ Testing external to workflow | ✗ Self-testing is optional (1 of 22 strategies) |
| **Progress Tracking** | ✗ Only automaticity metrics | ★ Fixed interval test scores | ★ Session satisfaction (subjective) |
| **Knowledge Consolidation** | ✗ Focuses on motivation, not retention | ★ Tests at 1 & 4 weeks, no adaptive review | ★ Metacognitive reflection only |
| **Note Flexibility** | ✗ Tracks habits, not content | ✗ Rigid flashcard format (term→definition) | ✗ 22 predefined strategies |
| **Sustained Engagement** | ★ Research-only app | ★ Generic Quizlet app | ✗ Low usage: "limited sessions" |

**Legend:** ✗ = Not addressed | ★ = Partially addressed

### The Void in Literature:
> **No integrated framework exists where:**
> 1. NLP/semantic similarity assesses **deep understanding** beyond memorization
> 2. Retrieval practice is **embedded** into the learning workflow, not separate
> 3. Real-time, **objective, granular analytics** track multiple learning dimensions
> 4. Adaptive systems **identify weak areas** and schedule targeted review
> 5. Students can use **any note format** without rigid constraints
> 6. **Sustained engagement** is achieved through immediate value and gamification

### What Consol Offers - Integrated Solution:

| Gap Area | Consol's Innovation |
|----------|---------------------|
| **Semantic Understanding** | ✅ SimCSE-based scoring (meaning, not exact wording) - 0-100% similarity |
| **Retrieval Practice** | ✅ Write notes → Immediately test recall (forced retrieval embedded) |
| **Progress Tracking** | ✅ Per-note scores + topic mastery + temporal trends + learning velocity |
| **Knowledge Consolidation** | ✅ Auto-flag low scores + adaptive review + error pattern analysis |
| **Note Flexibility** | ✅ Any format (bullets, paragraphs, formulas) - SimCSE adapts to all |
| **Sustained Engagement** | ✅ Gamification + instant feedback + visual progress + score improvements |

**Consol's Unique Contribution:**  
*First platform to synthesize NLP-based semantic assessment with embedded retrieval practice in a mobile self-regulated learning context*

---

## Slide 3A: CRITICAL GAP #1 - Semantic Understanding (Detailed)

### What Exists in Literature:
- **Stojanovic et al.:** Habit tracking based on **repetition frequency only**
  - No evaluation of learning quality or comprehension
  
- **Tran et al.:** Quizlet uses **exact match** for vocabulary testing
  - "Photosynthesis" ≠ "Process plants use to make food" ❌
  
- **Baars et al.:** Students **self-report** understanding
  - No objective measurement of comprehension depth

### The Critical Research Gap:
> **No existing study uses NLP/semantic similarity models to assess whether students truly understand concepts beyond memorization**

### What Consol Offers:
✅ **SimCSE-based semantic comparison** (Princeton NLP, 2021)
- Scores notes based on **meaning**, not exact wording
- "Photosynthesis" ≈ "Plants convert sunlight to energy" (85% similarity) ✓
- Differentiates between **memorization vs. understanding**
- Provides **quantitative semantic scores** (0-100%)

---

## Slide 4: CRITICAL GAP #2 - Retrieval Practice Integration

### What Exists in Literature:
- **Stojanovic et al.:** Focus on **habit formation**, not retrieval strength
  - Students log sessions but don't actively test recall
  
- **Tran et al.:** Separate testing phase (24 tests over 8 weeks)
  - Testing is **external to learning workflow**
  
- **Baars et al.:** App prompts strategy selection
  - Self-testing is **one of 22 optional strategies**, not mandatory

### The Critical Research Gap:
> **Retrieval practice is treated as separate from note-taking/learning, not integrated into the core workflow**

### What Consol Offers:
✅ **Seamless note-taking + testing integration**
- Students write notes → Immediately test recall
- **Forced retrieval practice** embedded in app flow
- Testing effect applied **during encoding**, not after
- **Dual coding:** Create notes (encoding) + Recall notes (retrieval)

---

## Slide 5: CRITICAL GAP #3 - Progress Tracking Limitations

### What Exists in Literature:
- **Stojanovic et al.:** Tracks **automaticity** (how habitual), not **learning outcomes**
  - ✗ No measurement of actual knowledge retention
  
- **Tran et al.:** Tracks **test scores** but only at fixed intervals
  - ✓ 24 short-term tests, 8 unit tests, 2 long-term tests
  - ✗ No continuous real-time feedback
  
- **Baars et al.:** Students log **session satisfaction** (subjective)
  - ✗ No objective performance metrics tracked

### The Critical Research Gap:
> **Limited real-time, objective, granular progress tracking across multiple learning dimensions**

### What Consol Offers:
✅ **Multi-dimensional real-time analytics**
- **Per-note performance:** Individual semantic scores for each note
- **Topic mastery:** Aggregate scores across related notes
- **Temporal trends:** Performance over time (daily/weekly/monthly)
- **Retrieval success rate:** % of notes correctly recalled
- **Learning velocity:** Rate of improvement per session

---

## Slide 6: CRITICAL GAP #4 - Knowledge Consolidation

### What Exists in Literature:
- **Stojanovic et al.:** Focus on **reducing motivational interference**
  - ✗ Doesn't address memory consolidation or retention
  
- **Tran et al.:** Measures retention at 1 week & 4 weeks post-intervention
  - ✓ Tests long-term retention
  - ✗ No spaced repetition algorithm
  - ✗ Students decide when to review (no optimization)
  
- **Baars et al.:** Emphasizes **metacognitive reflection**
  - ✓ Students evaluate learning satisfaction
  - ✗ No system for consolidating weak concepts

### The Critical Research Gap:
> **No adaptive system that identifies weak knowledge areas and schedules targeted review based on individual performance**

### What Consol Offers:
✅ **Intelligent knowledge consolidation**
- **Performance-based identification:** Low-scoring notes flagged automatically
- **Adaptive review scheduling:** More practice for weak areas
- **Spaced repetition ready:** Foundation for optimal spacing algorithms
- **Error pattern analysis:** Identifies systematic misunderstandings

---

## Slide 7: CRITICAL GAP #5 - Flexible Note Structures

### What Exists in Literature:
- **Stojanovic et al.:** Students define **study habits** (routines), not content structure
  - App tracks "when" and "how often," not "what" is learned
  
- **Tran et al.:** **Rigid flashcard format** (term → definition)
  - ✗ Cannot handle complex concepts, diagrams, or long-form notes
  
- **Baars et al.:** Students choose from **22 predefined strategies**
  - ✗ Strategies are fixed (summarizing, note-taking, concept mapping)
  - ✗ No support for personalized note formats

### The Critical Research Gap:
> **Existing apps enforce rigid content structures (flashcards, predefined templates) that don't match diverse student note-taking styles**

### What Consol Offers:
✅ **Unrestricted note flexibility**
- **Any format accepted:** Bullet points, paragraphs, diagrams, formulas
- **Student-generated content:** Students write notes in their own words/style
- **Variable length:** From short definitions to long explanations
- **Semantic engine adapts:** SimCSE handles any text format

---

## Slide 8: CRITICAL GAP #6 - App Usability & Engagement

### What Exists in Literature:
- **Stojanovic et al.:** Custom app built for research only
  - ✓ Tracks automaticity, gives feedback
  - ✗ Limited scope (habit logging), not publicly available
  
- **Tran et al.:** Uses **existing app (Quizlet)**, not custom-built
  - ✓ Proven usability, large user base
  - ✗ Generic tool, not optimized for specific educational theory
  
- **Baars et al.:** Custom app with gamification (stars, challenges)
  - ✓ 22 strategies, progress logs, gamified elements
  - ✗ **Low sustained usage** ("most students used app only for limited number of sessions")
  - ✗ Students only use when they perceive need for support

### The Critical Research Gap:
> **Custom educational apps struggle with sustained engagement; students abandon tools if they don't perceive immediate need or value**

### What Consol Offers:
✅ **Enhanced engagement mechanisms**
- **Gamification:** Points, levels, achievements for consistent use
- **Visual progress:** Clear performance dashboards, streak tracking
- **Immediate value:** Instant semantic feedback, no delayed gratification
- **Low friction:** Quick note entry + testing workflow
- **Intrinsic motivation:** Students see tangible score improvements

---

## Slide 9: What Makes Consol Unique - Summary

### Integration of Multiple Research Gaps:

| Research Gap | Consol's Innovation |
|--------------|---------------------|
| **Semantic Understanding** | First app to use SimCSE for comprehension assessment |
| **Retrieval Practice** | Embeds testing directly into note-taking workflow |
| **Progress Tracking** | Multi-dimensional real-time analytics dashboard |
| **Knowledge Consolidation** | Performance-based weak area identification + review |
| **Note Flexibility** | Accepts any note format, any length, any style |
| **Sustained Engagement** | Gamification + immediate feedback + visible progress |

### Consol = **Semantic-Enhanced Retrieval Practice Platform**

---

## Slide 10: Addressing Limitations of Existing Research

### Stojanovic et al. (2020) Limitations → Consol Solutions:

| Limitation | Consol's Approach |
|------------|-------------------|
| Only tracks **habit frequency**, not learning quality | Tracks **semantic comprehension scores** per note |
| Focuses on **motivational variables**, not outcomes | Measures **actual knowledge retention** objectively |
| 6-week study, no long-term follow-up | Designed for **continuous semester-long** use |

### Tran et al. (2022) Limitations → Consol Solutions:

| Limitation | Consol's Approach |
|------------|-------------------|
| **Exact match** only (recognition-based) | **Semantic similarity** (production-based understanding) |
| Pre-made flashcards, not student-generated | Students create **own notes** in own words |
| No adaptive difficulty or targeted review | **Performance-based** weak area identification |

### Baars et al. (2022) Limitations → Consol Solutions:

| Limitation | Consol's Approach |
|------------|-------------------|
| **Low sustained usage** reported | **Gamification + immediate value** boost engagement |
| 22 strategies overwhelming for students | **Single streamlined workflow:** Write → Test → Score |
| Self-reported satisfaction (subjective) | **Objective semantic scores** (quantitative) |

---

## Slide 11: Theoretical Contribution

### Consol Synthesizes Multiple Learning Theories:

1. **Testing Effect** (Roediger & Butler, 2011)
   - Retrieval practice strengthens memory

2. **Semantic Encoding** (Craik & Lockhart, 1972)
   - Deep processing via meaning improves retention

3. **Self-Regulated Learning** (Zimmerman, 2008)
   - Progress tracking enables metacognitive monitoring

4. **Gamification for Learning** (Deterding et al., 2011)
   - Game elements increase motivation & engagement

### Novel Contribution:
> **First platform to combine NLP-based semantic assessment with retrieval practice in a mobile self-regulated learning context**

---

## Slide 12: Empirical Validation Plan

### Addressing Research Gaps Through Consol Study:

1. **Semantic Understanding Gap:**
   - Measure correlation between semantic scores & exam performance
   - Compare Consol users vs. traditional note-takers

2. **Retrieval Practice Gap:**
   - Track frequency of retrieval attempts per student
   - Correlate retrieval frequency with retention rates

3. **Progress Tracking Gap:**
   - Analyze which metrics (semantic score, streak, session count) predict learning outcomes
   - A/B test dashboard designs for optimal engagement

4. **Knowledge Consolidation Gap:**
   - Measure improvement on low-scoring notes after targeted review
   - Test spaced repetition algorithm effectiveness

5. **Engagement Gap:**
   - Track daily active users, session duration, retention rate
   - Compare engagement metrics with Baars et al. (2022) findings

---

## Slide 13: Research Positioning

### How Consol Builds on Existing Literature:

```
┌─────────────────────────────────────────────────────┐
│         EXISTING RESEARCH FOUNDATION               │
├─────────────────────────────────────────────────────┤
│  Stojanovic (2020): Habit formation reduces MI     │
│  Tran (2022): Mobile apps improve retention        │
│  Baars (2022): SRL prompts + gamification work     │
└──────────────────┬──────────────────────────────────┘
                   │
                   │ Consol adds:
                   │ • Semantic NLP
                   │ • Integrated retrieval
                   │ • Real-time analytics
                   ▼
┌─────────────────────────────────────────────────────┐
│              CONSOL'S CONTRIBUTION                  │
├─────────────────────────────────────────────────────┤
│  First app to assess deep understanding via        │
│  semantic similarity + embed retrieval practice     │
│  + provide granular performance analytics          │
└─────────────────────────────────────────────────────┘
```

---

## Slide 14: Conclusion - Why Consol Matters

### The Problem:
- Students struggle with **effective note-taking** & **knowledge retention**
- Existing apps focus on **habit tracking** (Stojanovic) OR **rote memorization** (Quizlet) OR **strategy prompts** (Baars)
- **No app assesses semantic understanding** while integrating retrieval practice

### The Solution - Consol:
✅ **Semantic comprehension assessment** via SimCSE  
✅ **Integrated retrieval practice** (write notes → test recall)  
✅ **Real-time performance analytics** (per-note, per-topic, temporal)  
✅ **Flexible note-taking** (any format, any length)  
✅ **Gamified engagement** (points, streaks, achievements)  
✅ **Knowledge consolidation** (identify weak areas → targeted review)  

### Research Contribution:
> **Consol is the first mobile platform that uses NLP to bridge the gap between note-taking quality and knowledge retention through embedded retrieval practice**

---

## Backup Slide: Detailed Feature Comparison

### Semantic Similarity & Scoring
- **Gap:** No existing app uses semantic similarity for comprehension
- **Stojanovic:** ✗ No comprehension assessment
- **Tran:** ✗ Exact match only
- **Baars:** ✗ Self-reported understanding
- **Consol:** ✓ SimCSE semantic scores (0-100%)

### Progress Tracking  
- **Gap:** Limited real-time granular analytics
- **Stojanovic:** ✗ Only habit automaticity
- **Tran:** ★ Test scores at fixed intervals
- **Baars:** ★ Session logs + satisfaction ratings
- **Consol:** ✓ Per-note scores + temporal trends + mastery levels

### Knowledge Consolidation
- **Gap:** No adaptive weak area identification
- **Stojanovic:** ✗ Not addressed
- **Tran:** ✗ No targeted review system
- **Baars:** ★ Reflection prompts only
- **Consol:** ✓ Performance-based flagging + adaptive review

### Flexible Note Structures
- **Gap:** Rigid formats (flashcards, templates)
- **Stojanovic:** ✗ Habit routines only, no content
- **Tran:** ✗ Flashcard format only
- **Baars:** ✗ 22 predefined strategies
- **Consol:** ✓ Any format, any style, any length

### Interactive UI & Engagement
- **Gap:** Custom apps have low sustained usage
- **Stojanovic:** ★ Research-only app, limited scope
- **Tran:** ★ Generic Quizlet app
- **Baars:** ★ Students used "only for limited number of sessions"
- **Consol:** ✓ Gamification + instant feedback + visual progress

### NLP for Understanding
- **Gap:** No existing app uses NLP to assess comprehension
- **Stojanovic:** ✗ Not applicable
- **Tran:** ✗ Not applicable  
- **Baars:** ✗ Not applicable
- **Consol:** ✓ SimCSE transformer model for semantic analysis

---

**End of Presentation**
