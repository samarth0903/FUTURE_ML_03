import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
import spacy

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("stopwords")

print("\nLoading spaCy NLP model...")
nlp = spacy.load("en_core_web_sm")

print("\nLoading dataset...")

data = pd.read_csv("resume.csv")

data = data[["ID", "Resume_str", "Category"]]

data.rename(columns={"Resume_str": "Resume"}, inplace=True)

print("\nDataset Loaded Successfully")
print("Total Resumes:", len(data))


stop_words = set(stopwords.words("english"))

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"[^a-zA-Z ]", " ", text)

    words = text.split()

    words = [word for word in words if word not in stop_words]

    return " ".join(words)


print("\nCleaning resumes...")

data["clean_resume"] = data["Resume"].apply(clean_text)


# ------------------------------------------
# Load Job Description
# ------------------------------------------

print("\nReading job description...")

with open("job_description.txt", "r", encoding="utf-8") as f:
    job_description = f.read()

job_description_clean = clean_text(job_description)


# ------------------------------------------
# Skill Dictionary
# ------------------------------------------

skills_list = [

# Programming
"python","java","c++","javascript","sql","r",

# Data Science
"machine learning","deep learning","data science",
"data analysis","statistics","nlp",

# Libraries
"pandas","numpy","scikit learn","tensorflow","pytorch",

# Visualization
"tableau","power bi","matplotlib","seaborn","excel",

# Cloud
"aws","azure","gcp",

# DevOps
"docker","kubernetes",

# Soft Skills
"communication","leadership","project management"

]


# ------------------------------------------
# Skill Extraction Function
# ------------------------------------------

def extract_skills(text):

    text = text.lower()

    skills_found = []

    for skill in skills_list:

        if skill in text:
            skills_found.append(skill)

    return list(set(skills_found))


print("\nExtracting resume skills...")

data["skills"] = data["clean_resume"].apply(extract_skills)


# ------------------------------------------
# Extract Job Skills
# ------------------------------------------

job_skills = extract_skills(job_description_clean)

print("\nRequired Skills from Job Description:")
print(job_skills)


# ------------------------------------------
# TF-IDF Vectorization
# ------------------------------------------

print("\nVectorizing text data...")

tfidf = TfidfVectorizer(
    max_features=5000,
    ngram_range=(1,2),
    stop_words="english"
)

resume_vectors = tfidf.fit_transform(data["clean_resume"])

job_vector = tfidf.transform([job_description_clean])


# ------------------------------------------
# Similarity Calculation
# ------------------------------------------

print("\nCalculating similarity scores...")

similarity_scores = cosine_similarity(resume_vectors, job_vector)

data["score"] = similarity_scores


# ------------------------------------------
# Missing Skill Detection
# ------------------------------------------

def find_missing_skills(candidate_skills):

    missing = []

    for skill in job_skills:

        if skill not in candidate_skills:
            missing.append(skill)

    return missing


data["missing_skills"] = data["skills"].apply(find_missing_skills)


# ------------------------------------------
# Rank Candidates
# ------------------------------------------

data = data.sort_values(by="score", ascending=False)

data["rank"] = range(1, len(data)+1)


# ------------------------------------------
# Display Top Candidates
# ------------------------------------------

print("\nTop Candidates:\n")

top_n = 5

for i in range(top_n):

    candidate = data.iloc[i]

    print("Rank:", candidate["rank"])
    print("Resume ID:", candidate["ID"])
    print("Category:", candidate["Category"])
    print("Match Score:", round(candidate["score"],3))
    print("Skills:", candidate["skills"])
    print("Missing Skills:", candidate["missing_skills"])
    print("---------------------------------")


# ------------------------------------------
# Save Results
# ------------------------------------------

output = data[["rank","ID","Category","score","skills","missing_skills"]]

output.to_csv("ranked_candidates.csv", index=False)

print("\nResults saved to ranked_candidates.csv")


# ------------------------------------------
# Business Insight
# ------------------------------------------

print("\nBusiness Insight:")

print("This system automatically screens resumes and ranks candidates based on how well they match the job description.")
print("Recruiters can quickly shortlist candidates and identify missing skills required for the role.")