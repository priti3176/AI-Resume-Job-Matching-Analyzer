# 💼 AI Resume & Job Matching Analyzer

An AI-powered web application that analyzes a candidate's resume against a job description and provides resume-job matching, skill gap analysis, AI-powered recommendations, and personalized interview preparation.

## 🚀 Live Application

The application is built using Streamlit and can be deployed as a live web application.

## ✨ Features

- 📄 Upload resume in PDF format
- 💼 Paste a job description
- 🎯 Calculate Resume–Job Match Score using NLP
- 🛠️ Identify matching skills
- ⚠️ Identify missing skills
- 📊 Display resume and job description statistics
- 🤖 Generate AI-powered resume analysis using Google Gemini
- 📚 Provide personalized learning recommendations
- 🎯 Generate technical interview questions
- 📥 Download complete analysis report
- 🎨 Professional responsive Streamlit UI

## 🧠 How It Works

The application follows this workflow:

1. User uploads a resume in PDF format.
2. PyPDF2 extracts text from the resume.
3. The job description is entered by the user.
4. NLP-based similarity analysis calculates the resume-job match score.
5. The application identifies matching and missing skills.
6. Google Gemini analyzes the resume and job description.
7. Gemini generates:
   - Resume analysis
   - Experience summary
   - Education summary
   - Project relevance
   - Candidate strengths
   - Weaknesses
   - Skill gaps
   - Recommended learning
   - Interview focus
   - Technical interview questions
8. The user can download the complete analysis report.

## 🛠️ Tech Stack

### Programming Language
- Python

### Framework
- Streamlit

### NLP & Machine Learning
- Scikit-learn
- TF-IDF
- Cosine Similarity

### AI / Generative AI
- Google Gemini API
- Google GenAI SDK

### PDF Processing
- PyPDF2

### Data Processing
- Pandas

### Frontend
- Streamlit
- Custom CSS

## 📂 Project Structure

```text
AI-Resume-Job-Matching-Analyzer/
│
├── app.py
├── similarity.py
├── skills.py
├── requirements.txt
├── .gitignore
└── README.md
