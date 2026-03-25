# AI Resume Screening System (ML + Data Science)

## Project Overview

The **AI Resume Screening System** is a Machine Learning based web application that compares uploaded resumes with a job description and calculates a **matching score**.
It helps recruiters shortlist candidates automatically using AI.

This project is built using **Python, Flask, Machine Learning, and MySQL**.

---

## Features

* Upload multiple resumes (PDF)
* Enter job description
* AI-based similarity scoring
* PASS / FAIL prediction
* Resume ranking dashboard
* Graph visualization
* MySQL database storage
* Clean and simple UI

---

## Machine Learning Approach

This project uses:

* TF-IDF Vectorization
* Cosine Similarity
* Skill-based weighted scoring
* Text preprocessing (cleaning, stopwords removal)

Final Score =
60% Text Similarity + 40% Skill Matching

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* NumPy
* Matplotlib
* MySQL
* HTML/CSS
* XAMPP

---

## Project Structure

```
AI-Resume-ML
│
├── app.py
├── model.py
├── database.py
├── templates
│   ├── index.html
│   └── dashboard.html
├── static
│   ├── style.css
│   └── graph.png
├── uploads
└── README.md
```

---

## Installation & Setup

1. Clone repository

```
git clone <your-github-link>
```

2. Navigate to project folder

```
cd AI-Resume-ML
```

3. Install dependencies

```
pip install flask scikit-learn pandas numpy matplotlib PyPDF2 mysql-connector-python
```

4. Start MySQL using XAMPP

5. Create database

```
CREATE DATABASE resume_ai;
```

6. Run application

```
python app.py
```

7. Open browser

```
http://127.0.0.1:5000
```

---

## Output

* Resume similarity percentage
* PASS / FAIL status
* Ranking graph
* Stored results in MySQL database

---

## Use Case

This system helps:

* HR recruiters shortlist candidates
* Automate resume screening
* Reduce manual evaluation time

---

## Academic Purpose

This project is developed as part of **Data Science / AI Internship Project** submission.

---

