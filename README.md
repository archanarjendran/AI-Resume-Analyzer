
# AI Resume Analyzer

AI Resume Analyzer is a Django-based web application that helps users analyze their resumes and compare their skills with job descriptions.

Users can upload their resumes in PDF format, extract resume text, identify skills, and check how well their skills match a particular job role.

## Features

- Upload resumes in PDF format.
- Extract text from PDF resumes.
- Automatically identify technical and professional skills.
- Support skills from different IT domains, including DevOps, AWS, Python, Web Development, Software Testing, and Data Analytics.
- Paste job descriptions for comparison.
- Identify matching skills.
- Identify missing skills.
- Calculate resume-job match percentage.
- Display extracted resume text.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap 5
- SQLite
- PyPDF2
- Git and GitHub

## Project Structure

```text
AI-Resume-Analyzer/
│
├── analyzer/
│   ├── migrations/
│   ├── templates/
│   │   └── analyzer/
│   │       └── upload.html
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── utils.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/archanarjendran/AI-Resume-Analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Resume-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## How It Works

1. Enter a job description.
2. Upload your resume in PDF format.
3. The application extracts text from the resume.
4. The system identifies skills using keyword matching.
5. It compares resume skills with job description skills.
6. It displays matching skills, missing skills, and a match percentage.

## Note

The current version uses keyword-based skill extraction and matching. The match percentage represents the proportion of identified job-description skills found in the resume. It is not a trained AI model or a complete assessment of candidate suitability.

## Future Improvements

- Job role detection.
- Resume improvement suggestions.
- Skill recommendations.
- Advanced AI-based resume analysis.
- Downloadable analysis reports.

## Author

Archana Rajendran

GitHub: https://github.com/archanarjendran
