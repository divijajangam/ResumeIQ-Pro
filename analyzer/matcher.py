import re

def extract_keywords(text):

    words = re.findall(r"[A-Za-z+#.]+", text.lower())

    stopwords = {
        "the","a","an","and","or","to","for","of",
        "in","on","with","at","by","is","are","as",
        "be","this","that","from","your","our"
    }

    keywords = []

    for word in words:

        if len(word) > 2 and word not in stopwords:

            keywords.append(word)

    return set(keywords)


def match_resume_with_jd(resume_text, jd_text):

    resume_words = extract_keywords(resume_text)

    jd_words = extract_keywords(jd_text)

    matched = sorted(list(resume_words & jd_words))

    missing = sorted(list(jd_words - resume_words))

    if len(jd_words) == 0:
        percentage = 0
    else:
        percentage = round(
            (len(matched) / len(jd_words)) * 100
        )

    return percentage, matched, missing