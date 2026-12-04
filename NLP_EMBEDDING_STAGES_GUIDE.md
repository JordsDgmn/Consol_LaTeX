# NLP Embedding Stages Guide
## Understanding Vectorization and Embedding in Word2Vec, BERT, and SimCSE

---

## 🎯 **BASIC NLP PIPELINE (All Models)**

```
Raw Text → Tokenization → Vectorization/Embedding → Similarity Computation
```

---

## 📊 **WORD2VEC (Simple Word-Level)**

```
"king" 
   ↓
[Tokenization] 
   → word ID: 5234
   ↓
[Embedding Lookup] 
   → vector: [0.2, 0.5, -0.1, ..., 0.3] (300 dimensions)
   ↓
[Vectorization Complete]
   → Ready for math operations (king - man + woman ≈ queen)
```

**Key**: One word = One fixed vector

---

## 🧠 **BERT (Contextual Word-Level)**

```
"The bank is closed" vs "River bank"
   ↓
[Tokenization] 
   → ["The", "bank", "is", "closed"]
   → IDs: [101, 2924, 2003, 2701, 102]
   ↓
[Initial Embedding] 
   → Each token ID → 768-dim vector (lookup table)
   ↓
[Positional Encoding Added]
   → Add position information to each vector
   ↓
[12 Transformer Layers Process]
   → Context flows through attention mechanisms
   → "bank" vector changes based on surrounding words!
   ↓
[Final Contextualized Embeddings]
   → Each token has a unique 768-dim vector
   → "bank" (money) ≠ "bank" (river) even though same word!
```

**Key**: Same word = Different vectors depending on context

---

## ⚡ **SimCSE (Sentence-Level with BERT backbone)**

### **TRAINING (at Princeton - you download the result)**
```
"Photosynthesis converts light to energy"
   ↓
[Pass 1 through BERT with Dropout A]
   → Full BERT process → Extract [CLS] token
   → Embedding₁: [0.1, 0.3, ..., 0.5] (768-dim)
   ↓
[Pass 2 through BERT with Dropout B]  ⟵ DROPOUT ONLY HERE!
   → Full BERT process → Extract [CLS] token
   → Embedding₂: [0.1, 0.29, ..., 0.51] (768-dim, slightly different)
   ↓
[Contrastive Learning]
   → Pull Embedding₁ and Embedding₂ closer (positive pair)
   → Push away from other sentences (negative pairs)
   ↓
[Trained Model Saved]
   → unsup-simcse-bert-base-uncased
```

### **INFERENCE (what Consol actually uses)**
```
Original Note: "Photosynthesis converts light to energy"
Student Recall: "Photosynthesis turns light into chemical energy"
   ↓
[Tokenization for BOTH sentences]
   → Text₁: [101, 6302, 21783, 24759, ..., 102]
   → Text₂: [101, 6302, 7639, ..., 102]
   ↓
[Initial Token Embeddings]
   → Each token ID → 768-dim vector (embedding table lookup)
   ↓
[Positional Encoding]
   → Add position info to each token vector
   ↓
[12 BERT Transformer Layers] (NO DROPOUT!)
   → Multi-head attention processes all tokens
   → Each layer refines the representations
   ↓
[Extract [CLS] Token (Position 0)]
   → Text₁: embedding_A (768-dim) ⟵ This represents whole sentence
   → Text₂: embedding_B (768-dim) ⟵ This represents whole sentence
   ↓
[Cosine Similarity]
   → similarity = (A · B) / (||A|| × ||B||)
   → Result: 0.85 (85% similar)
   ↓
[Threshold Mapping]
   → 0.85 ≥ 0.81 → 3 stars ⭐⭐⭐
```

---

## 🔑 **KEY TERMINOLOGY**

### **Embedding vs Vectorization**
- **Same thing!** Both mean: converting text → numbers
- "Embedding" is the modern ML term
- "Vectorization" is the mathematical term

### **When Does Each Happen?**

| Stage | Word2Vec | BERT | SimCSE |
|-------|----------|------|--------|
| **Tokenization** | Word → ID | Text → Token IDs | Text → Token IDs |
| **Initial Embedding** | ID → Vector (done!) | ID → Vector (start) | ID → Vector (start) |
| **Contextualization** | ❌ None | ✅ 12 layers | ✅ 12 layers |
| **Final Embedding** | Static vector | Contextual vector per token | [CLS] vector for sentence |

---

## 💡 **SIMPLE MEMORY AID**

```
Word2Vec:  Word → Lookup → Vector ✅

BERT:      Word → Lookup → Transform × 12 → Contextual Vector ✅

SimCSE:    Sentence → BERT → Extract [CLS] → Sentence Vector ✅
           (Then compare two sentence vectors)
```

---

## 🎓 **FOR YOUR DEFENSE**

**If asked "When does embedding happen?"**

Answer: 
> "Embedding happens at multiple stages. **Initial embedding** occurs immediately after tokenization when token IDs are converted to 768-dimensional vectors through a lookup table. Then these embeddings are refined through **12 transformer layers** that add contextual information. Finally, for SimCSE, we extract the **[CLS] token embedding** at position 0, which aggregates information from all tokens to represent the entire sentence as a single 768-dimensional vector."

**If asked "Where's the dropout?"**

Answer:
> "Dropout only occurs during the **training phase** at Princeton NLP, where the same sentence passes through BERT twice with different dropout masks to create positive pairs for contrastive learning. During **inference** in Consol, there's no dropout—the model produces deterministic, consistent embeddings ensuring fairness in educational assessment."
