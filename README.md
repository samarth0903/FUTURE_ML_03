# AI-Powered Resume Screening System
An intelligent candidate screening system that automatically **analyzes resumes, extracts skills, compares them with job descriptions, and ranks candidates based on role fit** using Natural Language Processing and Machine Learning techniques.

---

# Table of Contents
- Project Overview
- Key Features
- Technology Stack
- Project Structure
- Installation
- Quick Start
- How It Works
- Code Walkthrough
- Sample Output
- Customization
- Troubleshooting
- Conclusion

---

# Project Overview

Hiring teams often receive **hundreds of resumes for a single job role**.  
Manually reviewing every resume is slow, inconsistent, and inefficient.

This project builds an **AI-based Resume Screening System** that automatically:

| Problem | Solution |
|-------|---------|
Too many resumes | Automatically screens and ranks candidates |
Manual evaluation | Uses ML scoring for consistent ranking |
Missing skill detection | Identifies candidate skill gaps |
Time-consuming recruitment | Reduces screening time significantly |

The system demonstrates how **Machine Learning and NLP can automate resume screening similar to modern Applicant Tracking Systems (ATS).**

---

# Key Features

| Feature | Description |
|------|-------------|
Resume Text Cleaning | Removes special characters, stopwords, and noise from resumes |
Skill Extraction | Detects important skills such as Python, SQL, ML, AWS etc. |
Job Description Parsing | Reads job requirements from a separate file |
TF-IDF Feature Extraction | Converts resume text into numerical features |
Similarity Scoring | Uses cosine similarity to measure candidate relevance |
Candidate Ranking | Ranks candidates based on job fit |
Skill Gap Analysis | Identifies missing skills in candidate resumes |
CSV Output | Saves ranked candidate results |

---

# Technology Stack

| Category | Tools |
|--------|------|
Programming Language | Python |
NLP Libraries | spaCy, NLTK |
Machine Learning | Scikit-learn |
Data Processing | Pandas, NumPy |
Text Processing | Regex |
Development Tools | VS Code, GitHub |

---

# Project Structure


resume-screening-system
│
├── resume_screening_system.py
├── resume.csv
├── job_description.txt
├── ranked_candidates.csv
└── README.md


| File | Description |
|-----|-------------|
resume_screening_system.py | Main Python script |
resume.csv | Resume dataset |
job_description.txt | Job role requirements |
ranked_candidates.csv | Output candidate ranking |
README.md | Project documentation |

---

# Installation

### 1. Clone Repository


git clone https://github.com/yourusername/resume-screening-system.git

cd resume-screening-system


### 2. Install Dependencies


pip install pandas numpy nltk spacy scikit-learn


### 3. Download spaCy Model


python -m spacy download en_core_web_sm


---

# Quick Start

Run the system:


python resume_screening_system.py


The system will:

1. Load resume dataset
2. Clean resume text
3. Extract skills
4. Read job description
5. Calculate similarity scores
6. Rank candidates
7. Save results

---

# How It Works

System pipeline:


Resume Dataset
↓
Text Cleaning
↓
Skill Extraction
↓
Job Description Processing
↓
TF-IDF Vectorization
↓
Cosine Similarity
↓
Candidate Ranking
↓
Skill Gap Detection


### Scoring Method

The system measures **similarity between resume text and job description** using:


TF-IDF Vectorization
+
Cosine Similarity


Higher score = better candidate fit.

---

# Code Walkthrough

## Step 1 – Load Dataset


data = pd.read_csv("resume.csv")


Loads resume dataset containing candidate information.

---

## Step 2 – Clean Resume Text


def clean_text(text):


Performs:

- Lowercasing
- Stopword removal
- Removing special characters

---

## Step 3 – Skill Extraction


def extract_skills(text):


Extracts important skills such as:

- Python
- Machine Learning
- SQL
- AWS
- Pandas
- Docker

---

## Step 4 – Job Description Processing


with open("job_description.txt") as f:


Reads job requirements from external file.

Example job description:


Python
Machine Learning
SQL
Data Analysis


---

## Step 5 – Resume Similarity Calculation


cosine_similarity(resume_vectors, job_vector)


Measures similarity between:


Resume content
VS
Job requirements


---

## Step 6 – Candidate Ranking


data.sort_values(by="score")


Candidates are ranked according to their similarity score.

---

## Step 7 – Skill Gap Detection


missing_skills


The system highlights skills missing from each candidate.

Example:


Candidate Skills:
python, machine learning

Required Skills:
python, machine learning, sql

Missing Skills:
sql


---

# Sample Output

Example terminal output:


Top Candidates

Rank: 1
Resume ID: 123456
Category: Data Science
Score: 0.87

Skills:
['python','machine learning','pandas']

Missing Skills:
['sql']


Output file generated:


ranked_candidates.csv


---

# Customization

You can easily customize the system.

### Change Job Role

Edit:


job_description.txt


---

### Add New Skills

Modify skill list in the code:


skills_list = [...]


---

### Change Model Settings


TfidfVectorizer(max_features=5000)


Adjust vocabulary size or n-grams.

---

# Troubleshooting

| Problem | Solution |
|------|---------|
spaCy model error | Run `python -m spacy download en_core_web_sm` |
Dataset not loading | Check dataset file name |
Slow execution | Reduce TF-IDF vocabulary size |
Missing skills detection incorrect | Update skill dictionary |

---

# Conclusion

This project demonstrates how **Machine Learning and Natural Language Processing can automate resume screening and candidate ranking**.

By combining:

- Text preprocessing
- Skill extraction
- TF-IDF vectorization
- Cosine similarity scoring

the system can **quickly identify the most suitable candidates and highlight skill gaps**