from flask import Flask, render_template, request
import os
from model import extract_text, match_resume
from database import insert_result
import matplotlib.pyplot as plt

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    job_desc = request.form['jobdesc']
    files = request.files.getlist('resumes')

    resume_texts = []
    names = []

    for file in files:
        path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(path)
        text = extract_text(path)
        resume_texts.append(text)
        names.append(file.filename)

    scores = match_resume(job_desc, resume_texts)

    results = []
    for name, score in zip(names, scores):
        percent = score * 100
        status = "PASS" if percent > 50 else "FAIL"

        insert_result(name, percent, status)
        results.append((name, percent, status))

    # graph
    labels = [r[0] for r in results]
    values = [r[1] for r in results]

    plt.figure()
    plt.bar(labels, values)
    plt.xticks(rotation=45)
    plt.ylabel("Score")
    plt.title("Resume Ranking")
    plt.tight_layout()
    plt.savefig("static/graph.png")
    plt.close()

    return render_template('dashboard.html', results=results)

if __name__ == '__main__':
    app.run(debug=True)