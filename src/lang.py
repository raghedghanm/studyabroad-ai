"""Detect the language of a question (French, English, Arabic...)."""
import re

from langdetect import DetectorFactory, LangDetectException, detect

DetectorFactory.seed = 0  # make results reproducible

ARABIC_CHARS = re.compile(r"[\u0600-\u06FF]")
LANG_NAMES = {"fr": "French", "en": "English", "ar": "Arabic"}


def detect_language(text: str) -> str:
    """Return 'fr', 'en', 'ar' (or another ISO code). Defaults to 'en' if unsure."""
    if ARABIC_CHARS.search(text):          # Arabic script is easy to spot
        return "ar"
    try:
        code = detect(text)
    except LangDetectException:
        return "en"
    return code if code in LANG_NAMES else "en"


def language_name(code: str) -> str:
    return LANG_NAMES.get(code, "English")
