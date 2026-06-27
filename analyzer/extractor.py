import re

# -----------------------------
# Email
# -----------------------------
def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"


# -----------------------------
# Phone
# -----------------------------
def extract_phone(text):

    pattern = r"(\+91[\-\s]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    return match.group() if match else "Not Found"


# -----------------------------
# Name
# -----------------------------
def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line.split()) <= 4 and len(line) > 3:

            if not any(word.lower() in line.lower() for word in [
                "resume",
                "curriculum",
                "email",
                "phone",
                "education"
            ]):

                return line

    return "Not Found"


# -----------------------------
# Skills
# -----------------------------
def extract_skills(text):

    skills_database = [

        "Python","Java","C","C++","HTML","CSS",

        "JavaScript","React","Flask","Django",

        "SQL","MySQL","MongoDB",

        "Git","GitHub",

        "Machine Learning",

        "Deep Learning",

        "Artificial Intelligence",

        "Prompt Engineering",

        "Canva",

        "Web Development",

        "Docker",

        "AWS",

        "Linux",

        "Data Structures",

        "Algorithms"

    ]

    found = []

    lower = text.lower()

    for skill in skills_database:

        if skill.lower() in lower:

            found.append(skill)

    return sorted(found)


# -----------------------------
# Education
# -----------------------------
def extract_education(text):

    education_keywords = [

        "B.Tech",

        "B.E",

        "Bachelor",

        "M.Tech",

        "MCA",

        "BCA",

        "MBA",

        "Intermediate",

        "SSC"

    ]

    result = []

    for line in text.split("\n"):

        for keyword in education_keywords:

            if keyword.lower() in line.lower():

                result.append(line.strip())

    return result


# -----------------------------
# College
# -----------------------------
def extract_college(text):

    for line in text.split("\n"):

        if "college" in line.lower():

            return line.strip()

    return "Not Found"


# -----------------------------
# Certifications
# -----------------------------
def extract_certifications(text):

    certs = []

    capture = False

    for line in text.split("\n"):

        if "certification" in line.lower():

            capture = True

            continue

        if capture:

            if line.strip() == "":

                break

            certs.append(line.strip())

    return certs


# -----------------------------
# Projects
# -----------------------------
def extract_projects(text):

    projects = []

    capture = False

    for line in text.split("\n"):

        if "project" in line.lower():

            capture = True

            continue

        if capture:

            if line.strip() == "":

                break

            projects.append(line.strip())

    return projects


# -----------------------------
# Experience
# -----------------------------
def extract_experience(text):

    experience = []

    capture = False

    for line in text.split("\n"):

        if "experience" in line.lower():

            capture = True

            continue

        if capture:

            if line.strip() == "":

                break

            experience.append(line.strip())

    return experience