# ==========================================
# utils.py
# BERT Based CV Screening Logic (FIXED)
# ==========================================

from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer, util
import nltk
from nltk.tokenize import sent_tokenize

nltk.download('punkt')

# Load BERT Model
model = SentenceTransformer('all-MiniLM-L6-v2')


# -----------------------------------------
# Extract text from PDF
# -----------------------------------------
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "
    return text.lower()


# -----------------------------------------
# Clean Skills
# -----------------------------------------
def clean_skills(job_input):
    return [skill.strip() for skill in job_input.split(",") if skill.strip()]


# -----------------------------------------
# BERT Similarity (Full JD vs CV)
# -----------------------------------------
def calculate_similarity(job_text, cv_text):

    embeddings = model.encode(
        [job_text, cv_text],
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    similarity_score = util.cos_sim(
        embeddings[0], embeddings[1]
    ).item()

    return round(similarity_score, 3)


# -----------------------------------------
# Skill Matching using BERT (FIXED)
# -----------------------------------------
def match_skills(cv_text, job_requirements, threshold=0.55):

    matched = []
    not_matched = []

    if not cv_text.strip():
        return [], job_requirements, 0.0

    # Break CV into proper sentences
    sentences = sent_tokenize(cv_text)

    if len(sentences) == 0:
        sentences = [cv_text]

    # Encode all sentences together (FAST)
    sentence_embeddings = model.encode(
        sentences,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    # Encode all skills together (FAST)
    skill_embeddings = model.encode(
        job_requirements,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    # Compute similarity matrix
    similarity_matrix = util.cos_sim(
        skill_embeddings,
        sentence_embeddings
    )

    for i, skill in enumerate(job_requirements):

        max_score = similarity_matrix[i].max().item()

        if max_score >= threshold:
            matched.append(f"{skill} (Score: {round(max_score,2)})")
        else:
            not_matched.append(f"{skill} (Score: {round(max_score,2)})")

    match_percentage = len(matched) / len(job_requirements)

    return matched, not_matched, round(match_percentage, 2)


# -----------------------------------------
# Eligibility
# -----------------------------------------
def check_eligibility(match_percentage):

    if match_percentage >= 0.7:
        return "Eligible ✅"
    else:
        return "Not Eligible ❌"