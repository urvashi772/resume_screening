# 🤖 AI-Powered CV Screening & Ranking System (BERT Based)

An intelligent CV Screening System built using **Streamlit** and **BERT (Sentence Transformers)** that performs semantic matching between Job Requirements and Candidate CVs.

This project simulates a real-world AI-based Applicant Tracking System (ATS).

---

## 🚀 Project Overview

Recruiters receive hundreds of resumes for a single job role.  
This system automates the screening process by:

- Extracting text from uploaded PDF CV
- Comparing job requirements with CV content using BERT embeddings
- Calculating semantic similarity
- Showing matched & unmatched skills
- Computing match percentage
- Deciding eligibility

---

## 🧠 Model Used

We use:

**Model:** `all-MiniLM-L6-v2`  
**Library:** Sentence-Transformers  
**Similarity Metric:** Cosine Similarity  

Why BERT?

Unlike traditional keyword matching (TF-IDF), BERT understands context:

Example:
- "Machine Learning" ≈ "ML"
- "Deep Learning" ≈ "Neural Networks"

This makes the system more intelligent and realistic.

---

## 📌 Features

✅ Upload CV in PDF format  
✅ Enter custom job requirements  
✅ Semantic skill matching  
✅ Skill-wise similarity score  
✅ Match percentage calculation  
✅ Eligibility decision  
✅ Ranking summary table  
✅ Clean modular project structure  

---

## 📂 Project Structure

```
CV_Screening_Project/
│
├── app.py              # Streamlit UI
├── utils.py            # BERT processing logic
├── requirements.txt    # Dependencies
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone Repository

```
git clone <your-repo-link>
cd CV_Screening_Project
```

---

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```
streamlit run app.py
```

After running, open:

```
http://localhost:8501
```

in your browser.

---

## 📊 How the System Works

### Step 1: PDF Processing
- Extract text from uploaded CV

### Step 2: Sentence Tokenization
- Break CV into sentences

### Step 3: BERT Embeddings
- Convert:
  - Job requirements
  - CV sentences  
  into vector embeddings

### Step 4: Similarity Calculation
- Compute cosine similarity between:
  - Each skill
  - Each CV sentence

### Step 5: Skill Matching
- If similarity ≥ threshold (default 0.55)
  → Skill is considered matched

### Step 6: Match Percentage

```
Match % = (Matched Skills / Total Skills) × 100
```

### Step 7: Eligibility Decision

- ≥ 70% → Eligible ✅  
- < 70% → Not Eligible ❌  

(Threshold customizable inside `utils.py`)

---

## 📈 Example Output

- Semantic Similarity Score: 0.78  
- Match Percentage: 75%  
- Matched Skills:
  - Python (Score: 0.82)
  - Machine Learning (Score: 0.76)

- Not Matched Skills:
  - SQL (Score: 0.42)

Eligibility: Eligible ✅

---

## 🔥 Why This Project Is Strong for Resume

✔ Uses Transformer-based NLP (BERT)  
✔ Implements semantic similarity  
✔ Modular code structure  
✔ Real-world ATS simulation  
✔ Production-style architecture  

---

## 🛠 Technologies Used

- Python
- Streamlit
- Sentence-Transformers
- PyPDF2
- NLTK
- Torch
- Cosine Similarity

---

## 🎯 Future Improvements

- Multi-CV ranking system
- Experience extraction (years detection)
- Skill heatmap visualization
- JD auto skill extraction
- Database integration
- Admin dashboard



## 📌 License

This project is for educational and portfolio purposes.
