def calculate_ats_score(text):

    score = 0

    suggestions = []

    text = text.lower()

    # Resume Length
    words = len(text.split())

    if words >= 350:
        score += 10
    else:
        suggestions.append("Increase resume content to at least 350 words.")

    # Contact Information
    if "@" in text:
        score += 10
    else:
        suggestions.append("Add a professional email address.")

    if any(char.isdigit() for char in text):
        score += 10
    else:
        suggestions.append("Add a phone number.")

    # Education
    if "education" in text:
        score += 10
    else:
        suggestions.append("Add an Education section.")

    # Skills
    if "skills" in text:
        score += 15
    else:
        suggestions.append("Add a Skills section.")

    # Experience
    if "experience" in text:
        score += 15
    else:
        suggestions.append("Add an Experience section.")

    # Projects
    if "project" in text:
        score += 10
    else:
        suggestions.append("Mention your academic or personal projects.")

    # Certifications
    if "certification" in text or "certifications" in text:
        score += 10
    else:
        suggestions.append("Include your certifications.")

    # GitHub
    if "github" in text:
        score += 5
    else:
        suggestions.append("Add your GitHub profile.")

    # LinkedIn
    if "linkedin" in text:
        score += 5
    else:
        suggestions.append("Add your LinkedIn profile.")

    if score > 100:
        score = 100

    return score, suggestions