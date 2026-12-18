AI Resume Screening System
An educational resume-screening prototype built with Python, basic NLP preprocessing, TF-IDF, cosine similarity, keyword-based skill matching, and Streamlit.
Objective
Compare PDF resumes with a user-provided job description, identify selected skills, rank resumes using transparent text-based scores, and display the results in a web dashboard.
Features
- Upload multiple PDF resumes.
- Paste a job description.
- Extract PDF text using pdfplumber.
- Clean text using regular expressions and NLTK English stop words.
- Convert documents to TF-IDF vectors with Scikit-learn.
- Calculate cosine similarity between each resume and the job description.
- Check a predefined list of 15 skills.
- Calculate a combined score using 50% TF-IDF similarity and 50% skill matching.
- Display a candidate ranking table and bar chart.
- Download results as CSV.
Technologies
Technology	Purpose
Python	Application logic
Pandas	Tabular results
pdfplumber	PDF text extraction
NLTK	English stop words
Regular expressions	Text cleaning and keyword matching
Scikit-learn	TF-IDF and cosine similarity
Streamlit	Interactive dashboard
Workflow
1. User enters a job description and uploads PDF resumes.
2. Text is extracted from each PDF.
3. Text is lowercased; email addresses, URLs, digits and punctuation are removed; extra spaces and English stop words are removed.
4. TF-IDF vectors are created for resumes and the job description.
5. Cosine similarity is calculated between each resume and the job description.
6. The application checks for 15 predefined skill phrases.
7. Skill coverage is calculated as (matched skills / 15) × 100.
8. Combined score is calculated as (TF-IDF score × 0.50) + (skill score × 0.50).
9. Results are sorted and displayed in Streamlit.
Skills checked
Python, SQL, Excel, Power BI, Tableau, Pandas, NumPy, Matplotlib, Statistics, Data Cleaning, Data Analysis, Data Visualization, Exploratory Data Analysis, Reporting, Communication.

The list is fixed in this prototype and should be adapted to each job description.
Sample experiment results
The initial Colab test used six sample resumes and one Data Analyst job description.
Resume	TF-IDF	Skill match	Combined
data engineer sample resume.pdf	35.80%	20.00%	27.90%
Data analytics resume.pdf	8.83%	46.67%	27.75%
senior datascientist sample resume.pdf	16.65%	13.33%	14.99%
business analyst sample resume.pdf	12.09%	13.33%	12.71%
python full stack sample resume.pdf	5.34%	6.67%	6.00%
java full stack sample resume.pdf	2.70%	6.67%	4.68%
Run locally
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AI-Resume-Screening-System
pip install -r requirements.txt
streamlit run app.py
Deployment
Deploy through Streamlit Community Cloud by connecting the GitHub repository and selecting app.py as the main file.
- GitHub repository: https://github.com/AkulaSrinithya24/AI-Resume-Screening-System.git
- Live application: https://ai-resume-screening-system-123.streamlit.app/



## Project Structure

```text
AI-Resume-Screening-System/
│
├── app.py
├── requirements.txt
├── README.md
│
└── documentation/
    └── AI_Resume_Screening_System_Project_Documentation.pdf
```
