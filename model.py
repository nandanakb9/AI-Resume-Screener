import PyPDF2
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# important skills list
skills = [
    "python","machine learning","data science","pandas","numpy",
    "flask","mysql","scikit learn","problem solving"
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

def extract_text(pdf_file):
    text = ""
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        text += page.extract_text()
    return clean_text(text)

def skill_score(job_desc, resume):
    score = 0
    for skill in skills:
        if skill in job_desc and skill in resume:
            score += 1
    return score / len(skills)

def match_resume(job_desc, resumes):
    job_desc = clean_text(job_desc)

    documents = [job_desc] + resumes
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])[0]

    final_scores = []
    for i, resume in enumerate(resumes):
        skill_match = skill_score(job_desc, resume)
        final = (similarity[i] * 0.6) + (skill_match * 0.4)
        final_scores.append(final)

    return final_scores