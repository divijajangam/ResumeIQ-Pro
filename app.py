from flask import Flask, render_template, request
import os

import config

from analyzer.parser import extract_text

from analyzer.extractor import (
    extract_name,
    extract_email,
    extract_phone,
    extract_skills,
    extract_education,
    extract_college,
    extract_projects,
    extract_experience,
    extract_certifications
)

from analyzer.ats import calculate_ats_score
from analyzer.matcher import match_resume_with_jd
from analyzer.strength import get_resume_strength

app = Flask(__name__)

app.secret_key = config.SECRET_KEY
app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = config.MAX_CONTENT_LENGTH


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        if "resume" not in request.files:
            return "Please upload a resume."

        resume = request.files["resume"]

        if resume.filename == "":
            return "Please select a resume."

        resume_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            resume.filename
        )

        resume.save(resume_path)

        resume_text = extract_text(resume_path)

        # Candidate Details
        name = extract_name(resume_text)
        email = extract_email(resume_text)
        phone = extract_phone(resume_text)

        # Resume Details
        skills = extract_skills(resume_text)
        education = extract_education(resume_text)
        college = extract_college(resume_text)
        experience = extract_experience(resume_text)
        projects = extract_projects(resume_text)
        certifications = extract_certifications(resume_text)

        # ATS Score
        ats_score, suggestions = calculate_ats_score(resume_text)

        # Resume Strength
        strength, strength_color, strength_message = get_resume_strength(
            ats_score
        )

        # Job Matching
        match_percentage = None
        matched_skills = []
        missing_skills = []

        if "job_description" in request.files:

            jd = request.files["job_description"]

            if jd.filename != "":

                jd_text = jd.read().decode(
                    "utf-8",
                    errors="ignore"
                )

                (
                    match_percentage,
                    matched_skills,
                    missing_skills
                ) = match_resume_with_jd(
                    resume_text,
                    jd_text
                )

        return render_template(

            "result.html",

            name=name,
            email=email,
            phone=phone,

            college=college,
            education=education,
            experience=experience,
            projects=projects,
            certifications=certifications,

            skills=skills,

            ats_score=ats_score,

            strength=strength,
            strength_color=strength_color,
            strength_message=strength_message,

            suggestions=suggestions,

            resume_text=resume_text,

            match_percentage=match_percentage,
            matched_skills=matched_skills,
            missing_skills=missing_skills

        )

    return render_template("upload.html")


if __name__ == "__main__":

    os.makedirs(
        app.config["UPLOAD_FOLDER"],
        exist_ok=True
    )

    app.run(debug=True)