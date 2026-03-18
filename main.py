from utils import extract_text, extract_skills
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_score(resume, job_desc):
    tfidf = TfidfVectorizer()
    vectors = tfidf.fit_transform([resume, job_desc])
    score = cosine_similarity(vectors[0:1], vectors[1:2])
    return score[0][0] * 100


import os

files = os.listdir()

resume_path = None
for file in files:
    if file.endswith(".pdf"):
        resume_path = file
        break

print("Using file:", resume_path)

import os

files = os.listdir()

resume_files = [f for f in files if f.endswith(".pdf")]

print("Found resumes:", resume_files)

results = []

job_desc = """
Looking for a Machine Learning Engineer with experience in Python, 
deep learning, NLP, and data analysis.
"""

for file in resume_files:
    resume_text = extract_text(file)
    score = match_score(resume_text, job_desc)
    results.append((file, score))

results.sort(key=lambda x: x[1], reverse=True)

print("\n=== Resume Ranking ===")
for name, score in results:
    print(f"{name} → {round(score, 2)}%")

resume_skills = extract_skills(resume_text)
job_skills = extract_skills(job_desc)

missing = list(set(job_skills) - set(resume_skills))

print("Match Score:", score)
print("Resume Skills:", resume_skills)
print("Missing Skills:", missing)
