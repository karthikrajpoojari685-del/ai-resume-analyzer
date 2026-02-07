from flask import Flask, request, jsonify
import pdfplumber
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

def clean_text(text):
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    return text.lower()
@app.route("/", methods=["GET"])
def home():
    return "Flask is running correctly"
@app.route("/analyze", methods=["POST"])
def analyze():
    resume = request.files["resume"]
    job_desc = request.form["job_desc"]

    resume_text = ""
    with pdfplumber.open(resume) as pdf:
        for page in pdf.pages:
            resume_text += page.extract_text()

    resume_clean = clean_text(resume_text)
    jd_clean = clean_text(job_desc)

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume_clean, jd_clean])

    score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]

    # 🔥 Missing skills logic
    resume_words = set(resume_clean.split())
    jd_words = set(jd_clean.split())
    missing_skills = list(jd_words - resume_words)

    return jsonify({
        "match_score": round(score * 100, 2),
        "missing_skills": missing_skills[:15]
    })


if __name__ == "__main__":
    app.run(port=5001)

