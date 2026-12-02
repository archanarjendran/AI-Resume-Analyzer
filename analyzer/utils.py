
from PyPDF2 import PdfReader
import re


# Complete IT Skills List

SKILLS = [

    # DevOps
    "DevOps",
    "Docker",
    "Kubernetes",
    "Jenkins",
    "CI/CD",
    "Terraform",
    "Ansible",
    "Linux",
    "Shell Scripting",
    "Bash",
    "PowerShell",
    "Containerization",
    "Container Orchestration",
    "Infrastructure as Code",

    # AWS and Cloud Computing
    "AWS",
    "Amazon Web Services",
    "Amazon EC2",
    "Amazon S3",
    "AWS Lambda",
    "AWS RDS",
    "IAM",
    "Cloud Computing",
    "Microsoft Azure",
    "Google Cloud Platform",
    "GCP",
    "Cloud Infrastructure",

    # Programming Languages
    "Python",
    "Java",
    "JavaScript",
    "TypeScript",
    "C++",
    "C",
    "C#",
    "PHP",
    "Ruby",
    "Go",
    "Kotlin",
    "Swift",
    "R",

    # Web Development
    "HTML",
    "CSS",
    "Bootstrap",
    "React",
    "Angular",
    "Vue.js",
    "Node.js",
    "Django",
    "Flask",
    "Express.js",
    "REST API",
    "API Development",

    # Database
    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "SQLite",
    "Oracle Database",
    "Microsoft SQL Server",
    "Redis",
    "Database Management",

    # Software Testing
    "Software Testing",
    "Manual Testing",
    "Automation Testing",
    "Selenium",
    "Cypress",
    "Playwright",
    "JUnit",
    "TestNG",
    "Pytest",
    "API Testing",
    "Performance Testing",
    "JMeter",
    "Postman",
    "Bug Tracking",
    "Test Case Design",

    # Version Control and Development Tools
    "Git",
    "GitHub",
    "GitLab",
    "Bitbucket",
    "VS Code",
    "Visual Studio",
    "Jira",
    "Maven",
    "Gradle",
    "NPM",

    # Data Science and Machine Learning
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analysis",
    "Data Visualization",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Power BI",
    "Tableau",
    "Excel",

    # Networking and Security
    "Networking",
    "TCP/IP",
    "DNS",
    "HTTP",
    "HTTPS",
    "Cybersecurity",
    "Network Security",
    "Ethical Hacking",
    "Penetration Testing",
    "Firewall",
    "Information Security",

    # Project Management and Methodologies
    "Agile",
    "Scrum",
    "SDLC",
    "STLC",
    "CI/CD Pipeline",
    "Project Management",

    # Professional Skills
    "Communication",
    "Problem Solving",
    "Teamwork",
    "Leadership",
    "Time Management",
    "Critical Thinking",
    "Adaptability"
]


# Extract Text from PDF

def extract_resume_text(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# Detect Skills from Resume or Job Description

def extract_skills(resume_text):

    found_skills = []

    for skill in SKILLS:

        pattern = (
            r'(?<![A-Za-z0-9])'
            + re.escape(skill)
            + r'(?![A-Za-z0-9])'
        )

        if re.search(pattern, resume_text, re.IGNORECASE):

            # Avoid detecting C separately when C++ is found
            if skill == "C" and "C++" in found_skills:
                continue

            found_skills.append(skill)

    return found_skills


# Compare Resume Skills with Job Description

def match_job_skills(resume_skills, job_description):

    required_skills = extract_skills(job_description)

    resume_skills_lower = [
        skill.lower() for skill in resume_skills
    ]

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in resume_skills_lower
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in resume_skills_lower
    ]

    if required_skills:

        match_percentage = round(
            (len(matched_skills) / len(required_skills)) * 100
        )

    else:

        match_percentage = 0

    return {
        'required_skills': required_skills,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'match_percentage': match_percentage
    }
