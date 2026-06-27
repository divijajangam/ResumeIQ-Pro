import pdfplumber


def extract_text(pdf_path):

    text = ""

    print("Opening:", pdf_path)

    with pdfplumber.open(pdf_path) as pdf:

        print("Pages:", len(pdf.pages))

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:

                text += page_text + "\n"

    # ----------------------------
    # Clean extracted text
    # ----------------------------

    text = text.replace("(cid:127)", "")
    text = text.replace("(cid:128)", "")
    text = text.replace("(cid:129)", "")
    text = text.replace("(cid:130)", "")
    text = text.replace("(cid:131)", "")
    text = text.replace("(cid:132)", "")
    text = text.replace("(cid:133)", "")
    text = text.replace("(cid:134)", "")
    text = text.replace("(cid:135)", "")

    text = text.replace("\xa0", " ")

    text = text.replace("•", "")

    text = text.replace("▪", "")

    text = text.replace("●", "")

    text = text.replace("✓", "")

    text = text.replace("✔", "")

    text = text.replace("►", "")

    text = text.replace("◆", "")

    text = text.replace("■", "")

    text = text.replace("❖", "")

    text = text.strip()

    return text