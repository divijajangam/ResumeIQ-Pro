def get_resume_strength(score):

    if score >= 90:
        return (
            "Excellent",
            "success",
            "Your resume is highly optimized for ATS and recruiters."
        )

    elif score >= 75:
        return (
            "Strong",
            "primary",
            "Your resume is good but can still be improved."
        )

    elif score >= 60:
        return (
            "Average",
            "warning",
            "Your resume needs a few important improvements."
        )

    else:
        return (
            "Weak",
            "danger",
            "Your resume requires significant improvements."
        )