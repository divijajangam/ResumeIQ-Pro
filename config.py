import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "ResumeIQPro2026"

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

MAX_CONTENT_LENGTH = 16 * 1024 * 1024