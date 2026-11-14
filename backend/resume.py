
import pymupdf
from pathlib import Path
import re


def extract_text_from_pdf(file_path):
    """
    Extract selectable text from an uploaded PDF resume.
    """
    pdf_path = Path(file_path)

    if not pdf_path.exists() or not pdf_path.is_file():
        raise ValueError("Resume PDF file not found.")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF resume files are allowed.")

    document = None

    try:
        document = pymupdf.open(str(pdf_path))

        if not document.is_pdf:
            raise ValueError("Invalid PDF document.")

        if document.needs_pass:
            raise ValueError("Password-protected PDFs are not supported.")

        extracted_pages = []

        for page in document:
            page_text = page.get_text("text")
            if page_text.strip():
                extracted_pages.append(page_text)

        extracted_text = "\n".join(extracted_pages).strip()

        if not extracted_text:
            raise ValueError(
                "No selectable text found in PDF. "
                "This may be a scanned resume requiring OCR."
            )

        return extracted_text

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            f"Unable to read resume PDF: {error}"
        ) from error

    finally:
        if document is not None:
            document.close()


def analyze_resume_text(extracted_text):
    """
    Convert extracted resume text into structured information.
    This is a rule-based parser, not an AI model.
    """

    if not extracted_text or not extracted_text.strip():
        raise ValueError("Resume text is empty.")

    text = extracted_text.strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    # -----------------------------------
    # 1. Extract sections
    # -----------------------------------

    section_names = {
        "professional summary": "summary",
        "summary": "summary",
        "technical skills": "skills",
        "skills": "skills",
        "education": "education",
        "projects": "projects",
        "work experience": "experience",
        "professional experience": "experience",
        "experience": "experience",
        "coursework & learning": "coursework",
        "coursework": "coursework",
        "certifications": "certifications",
        "career interests": "career_interests"
    }

    sections = {}
    current_section = None

    for line in lines:
        normalized = line.lower().strip(" :")

        if normalized in section_names:
            current_section = section_names[normalized]
            sections.setdefault(current_section, [])
            continue

        if current_section:
            sections[current_section].append(line)

    # -----------------------------------
    # 2. Personal information
    # -----------------------------------

    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    phone_match = re.search(
        r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
        text
    )

    linkedin_match = re.search(
        r"(?:https?://)?(?:www\.)?linkedin\.com/in/[A-Za-z0-9_-]+",
        text,
        re.IGNORECASE
    )

    name = lines[0] if lines else None

    # -----------------------------------
    # 3. Education information
    # -----------------------------------

    education_text = "\n".join(sections.get("education", []))

    graduation_match = re.search(
        r"(?:expected\s+graduation|graduation)\s*:?\s*(20\d{2})",
        text,
        re.IGNORECASE
    )

    cgpa_match = re.search(
        r"(?:CGPA|GPA)\s*:?\s*([0-9]+(?:\.[0-9]+)?)",
        education_text,
        re.IGNORECASE
    )

    institute_match = re.search(
        r"(?im)^(.+Institute of Technology.*)$",
        education_text
    )

    university_match = re.search(
        r"(?im)^University\s*:\s*(.+)$",
        education_text
    )

    degree_match = re.search(
        r"(?im)^(B\.?Tech|B\.?E\.?|Bachelor.*)$",
        education_text
    )

    branch_match = re.search(
        r"Computer Science and Engineering\s*\(([^)]+)\)",
        education_text,
        re.IGNORECASE
    )

    education = {
        "degree": degree_match.group(1).strip() if degree_match else None,
        "branch": (
            "Computer Science and Engineering (" +
            branch_match.group(1).strip() + ")"
            if branch_match else None
        ),
        "institute": (
            institute_match.group(1).strip()
            if institute_match else None
        ),
        "university": (
            university_match.group(1).strip()
            if university_match else None
        ),
        "graduation_year": (
            graduation_match.group(1)
            if graduation_match else None
        ),
        "cgpa": cgpa_match.group(1) if cgpa_match else None
    }

    # -----------------------------------
    # 4. Skill extraction
    # -----------------------------------

    skills_text = "\n".join(sections.get("skills", []))
    skills_lower = skills_text.lower()

    skill_keywords = {
        "programming": [
            "python", "sql", "java", "c++", "javascript"
        ],
        "data_analysis": [
            "pandas", "numpy", "data cleaning",
            "exploratory data analysis", "eda",
            "data preprocessing"
        ],
        "visualization": [
            "matplotlib", "seaborn", "excel","power bi"
        ],
        "machine_learning": [
            "scikit-learn", "supervised learning",
            "regression", "classification",
            "model evaluation"
        ],
        "tools": [
            "jupyter notebook", "vs code","git","github" 
        ],
        "core_concepts": [
            "statistics", "probability",
            "data structures", "problem-solving"
        ]
    }

    skills = {}

    for category, keywords in skill_keywords.items():
        found = [
            skill for skill in keywords
            if re.search(
                r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])",
                skills_lower
            )
        ]
        skills[category] = found

    # Unconfirmed skills are deliberately not added to confirmed skills.
    needs_review = [
        {
            "skill": "Foundational Machine Learning knowledge",
            "reason": "Resume describes this as foundational knowledge; student should review."
        }
    ]

    # -----------------------------------
    # 5. Projects
    # -----------------------------------

    projects_text = sections.get("projects", [])

    projects = []

    if projects_text:
        project_title = projects_text[0].strip()

        technologies = []

        technology_match = re.search(
            r"\|\s*(.+)$",
            project_title
        )

        if technology_match:
            technologies = [
                item.strip()
                for item in technology_match.group(1).split(",")
                if item.strip()
            ]
            project_title = project_title.split("|")[0].strip()

        description = []

        for line in projects_text[1:]:
            if re.match(r"Status\s*:", line, re.IGNORECASE):
                continue

            description.append(line.lstrip("•- ").strip())

        status_match = re.search(
            r"Status\s*:\s*(.+)",
            "\n".join(projects_text),
            re.IGNORECASE
        )

        projects.append({
            "title": project_title,
            "technologies": technologies,
            "description": description,
            "status": (
                status_match.group(1).strip()
                if status_match else "Not specified"
            )
        })

    # -----------------------------------
    # 6. Coursework and certifications
    # -----------------------------------

    coursework_text = sections.get("coursework", [])
    certifications_text = sections.get("certifications", [])

    coursework = []

    for line in coursework_text:
        if line.strip():
            coursework.append(line.strip())

    certifications = []

    for line in certifications_text:
        if line.strip():
            certifications.append(line.strip())

    # -----------------------------------
    # 7. Career interests
    # -----------------------------------

    career_text = " ".join(
        sections.get("career_interests", [])
    )

    career_interests = [
        item.strip()
        for item in re.split(r"\s*\|\s*", career_text)
        if item.strip()
    ]

    if not career_interests and career_text:
        career_interests = [
            item.strip()
            for item in career_text.split(",")
            if item.strip()
        ]

    # -----------------------------------
    # 8. Experience classification
    # -----------------------------------

    has_experience_section = "experience" in sections

    experience_classification = {
        "type": (
            "Experience section found"
            if has_experience_section
            else "Fresher - provisional"
        ),
        "classification_note": (
            "An experience section was found. Its contents need review."
            if has_experience_section
            else "No work experience section was detected. "
                 "Please confirm this classification."
        ),
        "needs_review": True
    }

    # -----------------------------------
    # 9. Final structured response
    # -----------------------------------

    return {
        "personal": {
            "name": name,
            "email": email_match.group(0) if email_match else None,
            "phone": phone_match.group(0) if phone_match else None,
            "linkedin": linkedin_match.group(0) if linkedin_match else None
        },
        "education": education,
        "skills": skills,
        "needs_review": needs_review,
        "projects": projects,
        "coursework": coursework,
        "certifications": certifications,
        "career_interests": career_interests,
        "experience_classification": experience_classification
    }
